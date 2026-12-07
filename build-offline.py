from pathlib import Path
import json,base64,re,mimetypes,zipfile
root=Path(__file__).resolve().parent
dist=root/'dist'; output=root.parents[1]/'Ragab-Home-Offline'
output.mkdir(exist_ok=True)
def enc(b): return base64.b64encode(b).decode()
files={p.relative_to(dist).as_posix():[mimetypes.guess_type(p.name)[0] or 'application/octet-stream',enc(p.read_bytes())] for p in dist.rglob('*') if p.is_file()}
report=root.parents[1]/'home-analysis/recovered-dimensions/dimensions-register-ar.md'
files['dimensions-register-ar.md']=['text/plain;charset=utf-8',enc(report.read_bytes())]
modules={}
for name in files:
 if name.endswith('.js') and name!='vendor/mqtt.min.js':
  code=(dist/name).read_text(encoding='utf-8-sig')
  def fix(m):
   dep=m[2].split('?')[0]
   if dep=='three': dep='vendor/three.module.js'
   elif dep.startswith('./'): dep=(Path(name).parent/dep).as_posix()
   else: raise ValueError(dep)
   return m[1]+json.dumps('atlas:'+dep)
  code=re.sub(r'(\bfrom\s*)([\'\"])([^\'\"]+)\2',lambda m:fix((None,m[1],m[3])),code)
  if name=='dimensions.js':
   code=re.sub(r'mobile.onclick=.*?;\s*\n}',"mobile.onclick=()=>alert('نسخة مستقلة: انقل ملف HTML إلى الجهاز وافتحه في المتصفح. احفظ تعديلاتك بزر Export project.');\n}",code,flags=re.S)
  modules[name]=code
shell=(dist/'index.html').read_text(encoding='utf-8-sig')
shell=re.sub(r'<script\b[^>]*>.*?</script>','',shell,flags=re.S)
shell=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(dist/m[1]).read_text()+'</style>',shell)
bootstrap=r'''
const packed=PACKED, moduleText=MODULES, urls={};
function resource(key){if(urls[key])return urls[key];const entry=packed[key];if(!entry)return null;const bytes=Uint8Array.from(atob(entry[1]),c=>c.charCodeAt(0));return urls[key]=URL.createObjectURL(new Blob([bytes],{type:entry[0]}));}
function remap(v){if(typeof v==='string')return packed[v]?resource(v):v;if(Array.isArray(v))return v.map(remap);if(v&&typeof v==='object')for(const k in v)v[k]=remap(v[k]);return v;}
const originalFetch=window.fetch.bind(window);
window.fetch=async function(input,opts){const key=String(input).replace(/^\.\//,'').split('?')[0];if(packed[key]){if(key.endsWith('.json')){const text=new TextDecoder().decode(Uint8Array.from(atob(packed[key][1]),c=>c.charCodeAt(0)));return new Response(JSON.stringify(remap(JSON.parse(text))),{headers:{'Content-Type':'application/json'}});}return originalFetch(resource(key));}return originalFetch(input,opts);};
const rewrite=node=>{if(node.nodeType!==1)return;for(const el of [node,...node.querySelectorAll('[src],[href]')])for(const attr of ['src','href']){const v=el.getAttribute(attr);if(v&&packed[v])el.setAttribute(attr,resource(v));}};
new MutationObserver(ms=>ms.forEach(m=>{if(m.type==='attributes')rewrite(m.target);else m.addedNodes.forEach(rewrite);})).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src','href']});
const imports={};for(const [name,code] of Object.entries(moduleText))imports['atlas:'+name]=URL.createObjectURL(new Blob([code],{type:'text/javascript'}));
const map=document.createElement('script');map.type='importmap';map.textContent=JSON.stringify({imports});document.head.appendChild(map);
const mqtt=document.createElement('script');mqtt.src=resource('vendor/mqtt.min.js');mqtt.onload=()=>{const app=document.createElement('script');app.type='module';app.textContent='import "atlas:app.js"';document.body.appendChild(app);};document.body.appendChild(mqtt);
const bar=document.createElement('div');bar.dir='rtl';bar.style='padding:12px;background:#e5f1e8;color:#183323;position:relative;z-index:5';bar.innerHTML='<strong>نسخة مستقلة • Offline</strong> — المقاسات تقريبية حيث لم تُقَس ميدانيًا. احفظ نسخة من تعديلاتك عبر Export project. <a id="dimensionReport" download="dimensions-register-ar.md">تنزيل سجل المقاسات</a>';document.body.prepend(bar);bar.querySelector('a').href=resource('dimensions-register-ar.md');
'''.replace('PACKED',json.dumps(files,separators=(',',':'))).replace('MODULES',json.dumps(modules,separators=(',',':')))
shell=shell.replace('</body>','<script>'+bootstrap.replace('</script','<\\/script')+'</script></body>')
target=output/'Ragab-Home-Offline.html';target.write_text(shell,encoding='utf-8')
(output/'اقرأني.txt').write_text('نسخة مستقلة تحتوي الموديل والصور والمخططات والمصادر والمكتبات.\nWindows: افتح Ragab-Home-Offline.html في Edge أو Chrome.\nAndroid: انقل الملف إلى Downloads ثم اختر فتح باستخدام متصفح يدعم JavaScript وWebGL. بعض تطبيقات إدارة الملفات تعرض معاينة فقط؛ يلزم فتحه في متصفح فعلي.\nالملف كبير بسبب تضمين الأرشيف الأصلي؛ انتظر التحميل. لا يحتاج إنترنت أو تشغيل اللابتوب.\nالتعديلات مستقلة لكل جهاز: Export project للحفظ ثم Import على الجهاز الآخر. حفظ المتصفح لملفات محلية قد يختلف؛ احتفظ بملف JSON.\nالتحكم في أجهزة IoT الفعلية يحتاج اتصالًا محليًا بالخادم والأجهزة؛ وضع العرض يعمل دون اتصال.\nتقرير المقاسات مضاف؛ لم يتم تحويل الأبعاد المتعارضة إلى أبعاد تنفيذية مؤكدة.\n',encoding='utf-8-sig')
with zipfile.ZipFile(output.parent/'Ragab-Home-Offline.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in output.iterdir():z.write(f,f.name)
print('Resources:',len(files),'Modules:',len(modules),'HTML bytes:',target.stat().st_size)
