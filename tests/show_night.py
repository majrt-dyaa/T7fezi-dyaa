"""ليلة الإعلان والشاشة الكبيرة: الأرقام النهائية صحيحة، والكشف متدرج، والبث لا يعرض إلا المعلن، والنص داخل الشاشة."""
from real import *
import sys
OV="""()=>{const bad=[],W=innerWidth,H=innerHeight;for(const e of $$('#slide :is(h2,.k,.sub,.who span,p,b,.nm2,.cKm,small,em)')){if(e.closest('.cTrack'))continue;const g=document.createRange();g.selectNodeContents(e);const q=g.getBoundingClientRect();if(q.width&&(q.left<-1||q.right>W+1||q.top<-1||q.bottom>H+1))bad.push(e.className+':'+e.textContent.slice(0,30))}
 const L=$$('.cLane');for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i].querySelector('.nm2').getBoundingClientRect(),b=L[j].querySelector('.nm2').getBoundingClientRect();if(Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>6)bad.push('lanes '+i+j)}return bad}"""
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+9e6;document.documentElement.requestFullscreen=undefined;window.upd=()=>{MCACHE.v=null;MEMO={};RENDER()}
 S.raw.meta.ev={w:curWeek(),t:'أسبوع الإتقان',d:'المراجعة هذا الأسبوع بنصف وجه إضافي'}
 S.raw.duels={list:[{id:'d',a:'g1',b:'g2',w:4,r:15}]};const st=weekEndAt()-864e5
 for(let w=1;w<=4;w++)for(let i=0;i<ST().length;i++)S.raw['w'+w]['s'+i]={trip:5+(i*7+w*5)%19,hal:20+(i*3+w)%20,hd:4}
 S.ben=S.benLive=[{id:'q',s:'s1',n:'محمد',g:'g2',l:'x',txt:'القليل الدائم خير من <b>الكثير</b> المنقطع',feat:true,ok:true,at:st},{id:'h',s:'s1',n:'محمد',g:'g2',l:'x',txt:'فائدة مخفية',feat:true,hide:true,at:st}]
 S.staff={role:'owner',uid:'demo',n:'مدير'};upd();showOpt={from:4,to:4,order:'asc',per:'mem'}}""")
 for w,h in ((1920,1080),(1280,720),(1024,768),(390,844)):
  t.set_viewport_size(dict(width=w,height=h));E("startShow()");n=E("SL.length");seen='';shots=len(sys.argv)>1
  for i in range(n):
   x=E(OV);assert not x,(w,i,x);seen+=E("$('#slide').innerText")
   if E("!!SL[si].run"):
    # تقليل الحركة: النتيجة النهائية مباشرة، والأرقام تطابق الترتيب
    o=E("()=>$$('.cLane').map(l=>[l.querySelector('.cKm b').textContent,l.querySelector('.cShip').getBoundingClientRect().left])");assert [a for a,_ in o]==E("ranked().map(x=>fmt(x.win))") and [q for _,q in o]==sorted(q for _,q in o),o
   if shots:t.wait_for_timeout(300);t.screenshot(path=f'{sys.argv[1]}/{w}_{i:02}.png')
   if i<n-1:E("nextSlide()")
  assert 'الكثير' in seen and '<b>' in seen and 'فائدة مخفية' not in seen and 'أسبوع الإتقان' in seen
  E("nextSlide()");assert not E("$('#show').classList.contains('on')||$('#slide').innerHTML")
 # الكشف: لا اسم قبل دوره
 k=E("starScenes([4]).map(x=>{const d=document.createElement('div');d.innerHTML=x.html;return [d.querySelectorAll('.who span').length,d.querySelectorAll('.off').length]})")
 ranks=E("new Set(studentsRanked([4]).filter(x=>x.rk<=3).map(x=>x.rk)).size");assert k[0]==[0,ranks] and [x[1] for x in k]==list(range(ranks,-1,-1)) and k[-1][0]>=ranks,k
 # المتعادلون كلهم
 E("()=>{for(let i=0;i<14;i++)S.raw.w4['s'+i]={trip:25,hal:40,hd:4};S.ben=S.benLive=[];upd()}")
 assert E("(d=>{d.innerHTML=starScenes([4]).pop().html;return d.querySelectorAll('.r1 .who span').length})(document.createElement('div'))")==min(14,E("ST().length"))
 for w,h in ((1280,720),(390,844)):
  t.set_viewport_size(dict(width=w,height=h));E("startShow()");m=E("SL.findLastIndex(x=>x.html.includes('cStars'))");E("i=>{si=i;drawSlide()}",m);x=E(OV);assert not x,x;E("endShow()")
 # الحركة: أثناءها يكملها الضغط ولا يتخطاها
 t.emulate_media(reduced_motion='no-preference');E("()=>{startShow();while(!SL[si].run)nextSlide()}");i=E("si");t.wait_for_timeout(900);assert E("!!castEnd")
 E("nextSlide()");assert E("si")==i and E("$('.cRace').classList.contains('done')") and E("$$('.cLane').map(l=>l.querySelector('.cKm b').textContent).join()===ranked().map(x=>fmt(x.win)).join()");t.keyboard.press('Escape');assert not E("$('#show').classList.contains('on')")
 # الشاشة الكبيرة للطالب، ثم الإخفاء أثناء البث
 t.emulate_media(reduced_motion='reduce');E("()=>{S.staff=null;upd();startBig()}");assert E("SL.some(x=>x.run)&&$$('.castBar button').length===2&&$('#show').matches('.auto')")
 E("()=>{S.raw.meta.hide=true;upd()}");txt=E("SL.map(x=>x.html).join()");assert E("!SL.some(x=>x.run)") and 'تنتظر الإعلان' in txt and 'cStar' not in txt and 'المركز' not in txt and 'نقطة' not in txt and 'النسبة' not in txt
 E("()=>{S.raw.meta.hide=false;upd()}");n=E("SL.length");E("n=>{for(let i=0;i<n;i++)nextSlide()}",n);assert E("si")==0 and E("$('#show').classList.contains('on')")
 E("$('[data-act=bigMap]').click()");assert E("document.body.classList.contains('big')&&!$('#show').classList.contains('on')&&!!$('.scr')");E("$('[data-act=big]').click()");assert not E("document.body.classList.contains('big')")
 assert not errors,errors
 print('show night ok')
