"""الرئيسية والجدارية والسجل: ما يهم الطالب أولًا، والبقية مطوية وموجودة، ولا أثر للنتائج عند الإخفاء."""
from real import *
OV="""()=>{const bad=[];if(document.documentElement.scrollWidth>innerWidth)bad.push('overflow')
 for(const e of $$('#view :is(h2,h3,h4,b,p,small,dd,dt,span,a,button)')){const q=e.getBoundingClientRect();if(q.width&&!e.closest('.tick,.smap,.track,.scr,.flScene,.tele')&&(q.left<-1||q.right>innerWidth+1))bad.push(e.textContent.slice(0,30))}return bad}"""
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("()=>{tickAt=Date.now()+900000;window.upd=n=>{history.replaceState(null,'','#'+n);MCACHE.v=null;MEMO={};RENDER()}}")
 E("""()=>{S.raw.wall={list:[{id:'l1',t:'الدرس الأول',cat:'درس علمي',at:Date.now()},{id:'l2',t:'رحلة قائد',cat:'رحلة قائد',at:Date.now()}]}
 S.raw.hall={list:[{id:'h1',t:'الترم الأول',y:'١٤٤٧',champ:'مكوك الاختبار الطويل الاسم',stars:['أحمد','خالد'],at:2},{id:'h2',t:'ترم أقدم',champ:'مكوك قديم',at:1}]}
 S.ben=S.benLive=[{id:'b1',s:'s1',n:'محمد',g:'g2',l:'l1',txt:'فائدة <b>طويلة</b> '.repeat(20),feat:true,ok:true,at:Date.now()},{id:'b2',s:'s2',n:'عبدالله',g:'g3',l:'l1',txt:'فائدة ثانية',ok:true,at:Date.now()-5}]
 S.raw.w4.s1.trip=S.raw.w4.s0.trip=105}""")
 for w in (320,390,768,1440):
  t.set_viewport_size(dict(width=w,height=900))
  for page in ('galaxy','wall','log'):E(f"upd('{page}')");t.wait_for_timeout(80);x=E(OV);assert not x,(w,page,x)
  E("upd('galaxy')")
  o=E("()=>({y:['.studentFlight','.weekBrief','.tick','.scr'].map(q=>$(q).getBoundingClientRect().top),folds:$$('.raceFold').map(f=>[f.dataset.part,f.offsetHeight,document.getElementById(f.getAttribute('aria-controls')).offsetHeight])})")
  assert o['y']==sorted(o['y']),o
  assert {f[0] for f in o['folds']}=={'team','order','events','weekly','top','fleet'} and all(f[1]>=44 and not f[2] for f in o['folds']),o
  E("$$('.raceFold').forEach(f=>f.click())");assert E("$$('.raceExtra').every(e=>e.offsetHeight>40)&&$('.mrace').offsetHeight>40&&$('.tele').offsetHeight>40"),w
  assert not E(OV),(w,E(OV));E("$$('.raceFold').forEach(f=>f.click())")
 # النص يظهر نصًا لا وسومًا
 E("upd('wall')");assert E("$('.openBook .wallQuote p').children.length===0&&$('.openBook .wallQuote').matches('.xl')&&$$('.wallBook').length===2&&$('.wallBook p').textContent==='فائدة ثانية'")
 E("()=>{S.ben=S.benLive=[];upd('wall')}");assert E("!!$('.bookEmpty')")
 # المتعادلون يظهرون معًا
 E("upd('galaxy')");txt=E("$('.weekBrief').innerText");assert 'سالم' in txt and 'محمد' in txt,txt
 E("upd('log')");assert E("(x=>x.includes('سالم')&&x.includes('محمد'))($('.weekStar dd').textContent)")
 # ولو كثر المتعادلون تظهر أسماؤهم كلها
 E("()=>{for(let i=0;i<5;i++)S.raw.w4['s'+i]={trip:105};upd('log')}");assert E("$$('.archiveTimeline li:first-child .starNames span').length")==5
 E("upd('galaxy')");assert 'أنت و٤ روّاد' in E("$('.weekBrief').innerText") and 'نجوم الأسبوع' in E("$('.tick').textContent")
 E("upd('log')");assert E("$('.hallStage').textContent.includes('مركبة الاختبار')&&$$('.archiveHall article').length===2")
 # عند الإخفاء لا اسم نجم ولا نقاط
 E("()=>{S.raw.meta.hide=true;upd('galaxy')}");txt=E("$('.weekBrief').outerHTML");assert 'سالم' not in txt and 'محمد' not in txt and '١٠٥' not in txt and 'بعد الإعلان' in txt
 E("()=>{S.raw.meta.hide=false;S.staff={role:'owner',uid:'demo',n:'مدير'};delete sess().va;upd('galaxy')}");assert E("!$('.raceFold')&&$('.tele').offsetHeight>40&&$('.sbar').offsetHeight>20")
 assert not errors,errors
 print('home, wall, log ok')
