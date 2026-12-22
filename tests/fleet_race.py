"""سباق المكوكات: الموقع يتبع المسافة، والتعادل، ووضوح النص، ولا أثر للنتائج عند الإخفاء، والحركة مرة واحدة."""
from real import *
CHECK="""()=>{const R=e=>e.getBoundingClientRect(),st=$('.fleetStage'),S0=R(st),bad=[],lanes=$$('.skyLane')
 if(document.documentElement.scrollWidth>innerWidth)bad.push('overflow')
 const box=e=>{const g=document.createRange();g.selectNodeContents(e);return R(g)},hit=(a,b)=>a.left<b.right-1&&a.right>b.left+1&&a.top<b.bottom-1&&a.bottom>b.top+1
 const txt=[...$$('.fleetStage .skyTitle h2,.fleetStage .skyTitle p'),...$$('.skyMarks b,.skyMarks small,.laneName>*,.laneKm')]
 for(const e of [...txt,...$$('.laneShip')]){const q=e.matches('.laneShip')?R(e):box(e);if(q.left<S0.left||q.right>S0.right||q.bottom>S0.bottom-40)bad.push('outside '+e.textContent)}
 for(let i=0;i<txt.length;i++)for(let j=i+1;j<txt.length;j++)if(hit(box(txt[i]),box(txt[j])))bad.push(txt[i].textContent+' × '+txt[j].textContent)
 for(const e of $$('.laneShip'))for(const x of txt)if(hit(R(e),box(x)))bad.push('ship × '+x.textContent)
 for(const e of $$('.laneName b,.crewRow summary b'))if(box(e).height>40)bad.push('wrap '+e.textContent)
 for(const e of $$('.skyLane,.crewRow summary,.crewLink'))if(R(e).width&&R(e).height<43.5)bad.push('small '+e.textContent)
 return {bad,x:lanes.map(e=>Math.round(R(e.querySelector('.laneShip')).left*10)/10),win:lanes.map(e=>ranked().find(r=>e.hash==='#group/'+r.id).win),own:$$('.skyLane.own').length}}"""
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+900000;history.replaceState(null,'','#groups');window.upd=()=>{MCACHE.v=null;MEMO={};RENDER()}
 window.score=f=>{for(const s of S.raw.students.list)for(let w=1;w<=4;w++)S.raw['w'+w][s.id]={trip:f(G().findIndex(g=>g.id===s.g),w)};upd()}}""")
 for f,tie in (("(g,w)=>60-g*9",0),("()=>25",1),("(g)=>g<2?50:20",1),("(g)=>g?0:70",1),("(g)=>400-g*60",0)):
  E(f"score({f})")
  for w in (320,360,390,768,899,1024,1440):
   t.set_viewport_size(dict(width=w,height=900));t.wait_for_timeout(50);o=E(CHECK)
   assert not o['bad'],(f,w,o['bad']);x,v=o['x'],o['win'];assert len(x)==len(v)>=5 and o['own']==1,o
   # الأبعد مسافةً أقرب إلى اليسار، والمتساوون على خط واحد.
   for i in range(1,len(x)):assert (abs(x[i]-x[i-1])<.2 if v[i]==v[i-1] else x[i]>=x[i-1]),(f,w,o)
 # كل مزايا البطاقات السابقة باقية
 E("score((g)=>60-g*9)");n=E("ranked().length")
 assert E("$$('.crewRow').length")==n-1 and E("$$('.fleet .crewLink').length")==n and E("$$('.fleet .crewLine').length")==E("ST().length")
 # قبل الإعلان: لا مسافات ولا مراكز ولا ترتيب
 E("()=>{S.raw.meta.hide=true;upd()}")
 assert E("!$('.skyLane')&&$$('.parkedFleet a').length===G().length&&!$('[data-published]')&&!/المركز [٠-٩]|باقٍ|[٠-٩] كم/.test($('.fleet').textContent)&&!/--p/.test($('.fleet').innerHTML)")
 assert E("$$('.parkedFleet a').map(a=>a.hash.slice(7)).join()===G().map(g=>g.id).join()")
 for w in (320,390,1440):t.set_viewport_size(dict(width=w,height=900));assert E("document.documentElement.scrollWidth<=innerWidth"),w
 E("()=>{S.raw.meta.hide=false;upd()}")
 t.emulate_media(reduced_motion='no-preference');n="$$('.laneShip').flatMap(x=>x.getAnimations()).length"
 E("()=>{fleetShown='';RENDER()}");assert E(n)>=5;E("RENDER()");assert E(n)==0
 t.emulate_media(reduced_motion='reduce');E("()=>{fleetShown='';RENDER()}");assert E(n)==0
 E("()=>{S.staff={role:'owner',uid:'demo',n:'مدير'};upd()}");assert E("$$('.skyLane').length===G().length&&$$('.gcard').length===G().length")
 assert not errors,errors
 print('fleet race ok')
