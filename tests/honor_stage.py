"""منصة لوحة الشرف: الترتيب والتعادل، ووضوح النص داخل الشاشة، ومنصة المشرف، ولا أثر للنتائج عند الإخفاء."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+900000;history.replaceState(null,'','#board');lbWeek=4
 window.score=a=>{for(let i=0;i<12;i++)S.raw.w4['s'+i]={trip:a[i]||0};MCACHE.v=null;MEMO={};RENDER()}
 ;['عبدالرحمن القحطاني','عبدالوهاب الشهراني','عبداللطيف العبدالسلام'].forEach((n,i)=>S.raw.students.list[i].n=n)}""")
 # أعلى الكثيب من المركز: المتعادلون على ارتفاع واحد.
 for scores,ranks in (([30,20,10],[1,2,3]),([30,30,20],[1,1,3]),([30,20,20],[1,2,2]),([30,30,30],[1,1,1]),([30,20],[1,2]),([30],[1]),([30,20,10,10],None),([],None)):
  E("a=>score(a)",scores)
  for w in (320,390,768,1024,1440):
   t.set_viewport_size(dict(width=w,height=900));t.wait_for_timeout(60)
   o=E("""()=>{const R=e=>e.getBoundingClientRect(),st=$('.honorStage'),rows=$$('.honorPodium.peaks .honorRow'),bad=[]
    if(document.documentElement.scrollWidth>innerWidth)bad.push('overflow')
    const S0=R(st);for(const r of rows)for(const e of r.querySelectorAll('b,small,.planet,.place span,.northStar')){const q=R(e);if(q.width&&(q.left<S0.left-1||q.right>S0.right+1||q.top<S0.top-1||q.bottom>S0.bottom+1))bad.push('outside '+e.textContent)}
    for(const e of $$('.peaks .honorRow>div>b')){const x=e.firstChild;let i=0;for(const w of x.data.split(' ')){const g=document.createRange();g.setStart(x,i);g.setEnd(x,i+w.length);if(new Set([...g.getClientRects()].map(q=>Math.round(q.top))).size>1)bad.push('split '+w);i+=w.length+1}}
    const txt=[...$$('.stageHead h2,.stageHead p,.honorTools button,.honorTools select'),...rows.flatMap(r=>[...r.querySelectorAll(':scope>div:not(.craft)')])].filter(e=>e.offsetWidth)
    const box=e=>{const g=document.createRange();g.selectNodeContents(e);return e.matches('select')?R(e):R(g)}
    for(let i=0;i<txt.length;i++)for(let j=i+1;j<txt.length;j++){if(txt[i].contains(txt[j]))continue;const a=box(txt[i]),b=box(txt[j]);if(a.left<b.right-1&&a.right>b.left+1&&a.top<b.bottom-1&&a.bottom>b.top+1)bad.push(txt[i].textContent.slice(0,14)+' × '+txt[j].textContent.slice(0,14))}
    return {bad,h:rows.map(r=>Math.round(R(r.querySelector('.dune')).height)),n:rows.map(r=>+toLatin(r.querySelector('.place').textContent.trim())),flat:$$('.flat .honorRow').length}}""")
   assert not o['bad'],(scores,w,o['bad'])
   if ranks:
    assert o['n']==ranks,(scores,o)
    assert all((o['h'][i]==o['h'][j])==(ranks[i]==ranks[j]) and (ranks[i]>=ranks[j] or o['h'][i]>o['h'][j]) for i in range(len(ranks)) for j in range(len(ranks))),(scores,o)
   else:assert o['flat']==len(scores)
 E("()=>{score([30,20,10]);S.raw.meta.hide=true;MCACHE.v=null;emit()}");t.wait_for_function("!$('.honorStage')",timeout=5000)
 # المشرف يرى المنصة نفسها بأرقام واضحة حتى والنتائج مخفية.
 E("()=>{S.staff={role:'owner',uid:'demo',n:'مدير'};MCACHE.v=null;RENDER()}")
 for w in (390,1440):
  t.set_viewport_size(dict(width=w,height=900));assert E("$$('.honorStage.peaks,.honorPodium.peaks .honorRow').length===3&&$('.northStar').getBoundingClientRect().top>=$('.honorStage').getBoundingClientRect().top&&!!$('.tw table')"),w
 # الحركة مرة واحدة لكل ترتيب
 t.emulate_media(reduced_motion='no-preference');n="$$('.honorPodium .honorRow').flatMap(x=>x.getAnimations()).length"
 E("()=>{stageShown='';RENDER()}");assert E(n)==3;E("RENDER()");assert E(n)==0
 assert not errors,errors
 print('honor stage ok')
