from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 t.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 for u in (3,4):
  diff=E("""u=>{const a=[],m=S.raw.meta; m.upTo=u;m.msn=[{t:'اختبار',w:u+1}];m.start=new Date(Date.now()-((u+1)*7+1)*86400000).toISOString().slice(0,10)
  const now=Date.now();Date.now=()=>now;const run=v=>{S.raw['w'+(u+1)]={s0:{trip:v,_msg:v?'a':'b',_msn:v?{p:30}:false}};S.raw.bonus={list:[{s:'s0',w:u+1,v,note:'خاص'+v}]};S.raw.duels={list:[{a:'g1',b:'g2',w:u+1,r:70}]};MEMO={};MCACHE.v=null
  return [vGalaxy,vGroups,vBoard,vWall,vLog,vMe,()=>vGroup({a:'g1'})].map(f=>f({}).replace(/data-clock>[^<]*/g,'data-clock>'))}
  const x=run(0),y=run(999);return x.map((s,i)=>{if(s===y[i])return true;let j=[...s].findIndex((c,j)=>c!==y[i][j]);return [i,s.slice(j-20,j+55),y[i].slice(j-20,j+55)]})}""",u)
  print('upTo',u,diff);assert all(x==True for x in diff)
 E("""()=>{tickAt=Date.now()+900000;window.orig=Store.merge;window.writes=[];Store.merge=async (id,v)=>{writes.push([id,v]);return orig(id,v)};window.confirm=m=>{window.promptTxt=m;return window.okay||false};window.jump=h=>{history.replaceState(null,'','#'+h);RENDER()};S.staff={role:'owner',uid:'demo',n:'المشرف'};S.raw.meta.upTo=3;MCACHE.v=null;jump('admin/vis')}""")
 for w in [320,390,1440]:
  t.set_viewport_size(dict(width=w,height=850))
  vals=E("""()=>{let a=JSON.stringify(S.raw),s=JSON.stringify(ranked()),b=$('[data-act=previewWeek]');b.click();let v=[$('#weekDraft').innerText.includes('معاينة غير منشورة'),JSON.stringify(S.raw)===a,JSON.stringify(ranked())===s,window.writes.length,document.documentElement.scrollWidth-innerWidth];b.click();v.push(!$('#weekDraft').textContent);return v}""")
  print(w,vals);assert vals==[True,True,True,0,0,True]
 E("$('#vNext').click()");print(E('promptTxt'));assert E("writes.length===0")
 E("""()=>{window.expected=publicationAt(4).groups.map(g=>g.win);window.okay=true;$('#vNext').click()}""")
 t.wait_for_timeout(300)
 print(E("[writes,M().upTo]"));assert E("writes.length===1&&M().upTo===4")
 print('true preview',E("""()=>{const m=S.raw.meta;m.upTo=3;S.raw.duels={list:[{a:'g1',b:'g2',w:4,r:70}]};m.start=new Date(Date.now()-36*86400000).toISOString().slice(0,10);MCACHE.v=null;MEMO={};const before=JSON.stringify(publicationAt(4));m.upTo=4;MCACHE.v=null;MEMO={};return before===JSON.stringify({groups:ranked(),students:studentsRanked()})}"""))
 assert E("""()=>{S.raw.meta.upTo=0;MCACHE.v=null;jump('admin/vis');return !!$('[data-act=prevWeek]')&&!$('#vNext')}""")
 E("$('[data-act=prevWeek]').click()");t.wait_for_timeout(150);print(E("writes"))
 assert E("""()=>{S.raw.meta.upTo=0;S.raw.meta.start=new Date().toISOString().slice(0,10);MCACHE.v=null;RENDER();return $('[data-act=prevWeek]').disabled}""")
 assert E("""()=>{S.raw.meta.upTo=16;MCACHE.v=null;RENDER();return !$('#vNext')&&!$('#weekDraft')}""")
 assert E("""()=>{S.raw.meta.upTo=2;MCACHE.v=null;S.staff.role='sup';jump('admin/dash');$('[data-act=previewWeek]').click();return !$('#vNext')&&!$('#vSave')&&!!$('#weekDraft').textContent}""")
 E("S.staff=null;emit()");assert E("!$('.publishBox')");assert not errors,errors;print('pass',errors)
