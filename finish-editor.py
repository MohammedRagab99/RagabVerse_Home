from pathlib import Path
p=Path(__file__).parent/'dist';f=p/'enhancements.js';s=f.read_text(encoding='utf8')
needle="form.elements.fixtures.value=JSON.stringify"
insert="""for(const [key,label] of [['lip','Vertical lip (mm)'],['recess','LED recess (mm)'],['shadowGap','Shadow gap (mm)'],['curtainPocket','Curtain pocket (mm)']]){const field=document.createElement('label');field.className='field';field.textContent=label;const input=document.createElement('input');input.type='number';input.name=key;input.min='0';input.max='500';input.value=Math.round((c[key]||0)*1000);field.appendChild(input);form.insertBefore(field,form.querySelector('button'));} """
s=s.replace(needle,insert+needle)
s=s.replace("commit(()=>{r.ceiling=ceiling;","for(const key of ['lip','recess','shadowGap','curtainPocket'])ceiling[key]=+form.elements[key].value/1000;if(ceiling.type==='none')ceiling.drop=0;commit(()=>{r.ceiling=ceiling;")
f.write_text(s,encoding='utf8')
f=p/'app.js';s=f.read_text(encoding='utf-8-sig');needle=" for(const o of p.objects){if(!ids.has(o.room)"
insert=""" for(const r of p.rooms){const c=r.ceiling;if(c&&(!['flat','island','tray','none'].includes(c.type)||!finite(c.drop,0,.6)||!finite(c.inset,0,1)||!finite(c.trayWidth,.05,1)))throw new Error('Invalid ceiling dimensions.');}
 if(p.fixtures){if(!Array.isArray(p.fixtures)||p.fixtures.length>1000)throw new Error('Invalid fixture list.');const seen=new Set();for(const f of p.fixtures){if(!safeId(f.id)||seen.has(f.id)||!ids.has(f.room)||!finite(f.x)||!finite(f.z)||typeof f.type!=='string')throw new Error('Invalid fixture.');seen.add(f.id);}}
"""
s=s.replace(needle,insert+needle)
# Furniture types are rendered by scene.js, including the custom library.
s=s.replace("'shelf','", "'shelf','library','")
f.write_text(s,encoding='utf8')

