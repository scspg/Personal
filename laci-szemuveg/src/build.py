import base64,json,os,re,sys
d=os.path.dirname(os.path.abspath(__file__));root=os.path.dirname(d)
t=open(f'{d}/template.html').read();data=open(f'{d}/data.js').read()
imgs={}
for f in sorted(os.listdir(f'{root}/kepek/web')):
    k=f.rsplit('.',1)[0];imgs[k]='data:image/webp;base64,'+base64.b64encode(open(f'{root}/kepek/web/{f}','rb').read()).decode()
used=set(re.findall(r'img: "([^"]+)"',data))|set(re.findall(r'\["(g1320[^"]+|mf1320-[a-z]+|mfp574-front)"',data))|set(re.findall(r'\{\{IMG:([^}]+)\}\}',t))
missing=used-set(imgs); assert not missing, missing
jsmap={k:imgs[k] for k in sorted(imgs) if f'"{k}"' in data}
t=re.sub(r'\{\{IMG:([^}]+)\}\}',lambda m:imgs[m.group(1)],t)
t=t.replace('{{IMGMAP}}',json.dumps(jsmap)).replace('{{DATA}}',data)
scripts=re.findall(r'<script>(.*?)</script>',t,re.S)
for sc in scripts: assert '</script' not in sc and '<!--' not in sc
os.makedirs(f'{root}/dist',exist_ok=True);open(f'{root}/dist/laci-szemuveg.html','w').write(t)
print('ok',len(t)//1024,'KB',len(jsmap),'imgs')
