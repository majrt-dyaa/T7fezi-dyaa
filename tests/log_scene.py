"""مشهد الأسبوع في السجل: المواضع من نتائج الأسابيع نفسها، وتتقدّم مع الوقت، وداخل الإطار، ولا أثر لها والنتائج مخفية."""
from real import *
READ="""()=>$$('.archiveEntry').map(e=>{const F=e.querySelector('.weekScene').getBoundingClientRect(),w=+e.id.split('-').pop(),I=[...e.querySelectorAll('.weekScene i')]
 return{w,label:e.querySelector('.weekScene').getAttribute('aria-label'),x:I.map(i=>F.right-i.getBoundingClientRect().right),own:I.filter(i=>i.matches('.own')).length,
  inside:I.every(i=>{const r=i.getBoundingClientRect();return r.left>=F.left&&r.right<=F.right&&r.top>=F.top&&r.bottom<=F.bottom}),
  art:I.every(i=>document.querySelectorAll('[id="'+i.querySelector('use').getAttribute('href').slice(1)+'"]').length===1),win:G().map(g=>ranked(released().filter(k=>k<=w)).find(r=>r.id===g.id).win)}})"""
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("()=>{tickAt=Date.now()+9e6;window.upd=()=>{MCACHE.v=null;MEMO={};RENDER()};setSess({g:'g1',sid:'s0'});history.replaceState(null,'','#log');upd()}")
 def check(w,weeks,groups):
  t.set_viewport_size({'width':w,'height':844});E("upd()");t.wait_for_timeout(150);r=E(READ)
  assert len(r)==weeks and all(e['inside'] and e['art'] and e['own']==1 and len(e['x'])==groups for e in r),(w,r)
  for e in r:
   # المركبة الأبعد في النتائج أبعد في المشهد، والمتساويتان متساويتان
   for i in range(groups):
    for j in range(groups):
     if e['win'][i]>e['win'][j]+1:assert e['x'][i]>=e['x'][j]-.5,(w,e)
  for new,old in zip(r,r[1:]):assert all(a>=c-.5 for a,c in zip(new['x'],old['x'])),(w,new['w'])
  assert E("document.documentElement.scrollWidth<=innerWidth"),w
  return r
 for w in (320,390,1280):r=check(w,4,6)
 assert 'مركبة العطاء ٣٥٤' in r[0]['label'],r[0]['label']
 assert E("vLog()===vLog()")
 # عند الإخفاء لا مشهد ولا مواضع
 E("()=>{S.raw.meta.hide=true;upd()}");assert E("!$('.weekScene')&&!$('#view').innerHTML.includes('ws-g')")
 # أطول ترم وأكثر مجموعات
 E("""()=>{S.raw.meta.hide=false;S.raw.meta.start=new Date(Date.now()-111*864e5).toISOString().slice(0,10);S.raw.meta.upTo=16
  S.raw.groups={list:Array.from({length:12},(_,i)=>({id:'g'+(i+1),n:'مركبة '+(i+1),c:'#4FB3AE',e:'🚀'}))}
  S.raw.students.list.forEach((s,i)=>s.g='g'+(i+1));for(let w=1;w<=16;w++)S.raw['w'+w]=Object.fromEntries(S.raw.students.list.map((s,i)=>[s.id,{trip:30+i*5}]))}""")
 check(390,16,12)
 ms=E("()=>{let m=1e9;for(let i=0;i<6;i++){MEMO={};MCACHE.v=null;const t=performance.now();vLog();m=Math.min(m,performance.now()-t)}return m}");assert ms<250,ms
 # وإعادة الرسم بلا تغيير في البيانات لا تعيد الحساب
 assert E("()=>{let n=0;const o=ranked;ranked=w=>{n++;return o(w)};vLog();ranked=o;return n}")==0
 assert not errors,errors
 b.close();print('log scene ok')
