"""خريطة منازل الحفظ في رحلتي: الحالات، والوصول للسجل، والمقاسات، وعدم تسريب نتيجة غير معلنة."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 # أربعة أسابيع معتمدة: مكتملة، قوية، على الطريق، بلا رصد.
 E("""()=>{tickAt=Date.now()+900000;history.replaceState(null,'','#me');const m=itemMax(items().find(i=>i.cat==='hal')),k=items().find(i=>i.cat==='hal').k
 S.raw.w1.s0={[k]:m};S.raw.w2.s0={[k]:m*.8};S.raw.w3.s0={[k]:m*.4};S.raw.w4.s0={};setSess({sid:'s0',g:'g1'})
 window.again=()=>{window.old=$('.journey');MCACHE.v=null;MEMO={};emit()}
 window.lv=()=>$$('.jmStop').map(x=>x.dataset.l).join('');again()}""")
 fresh=lambda:t.wait_for_function("!!$('.journey')&&$('.journey')!==old",timeout=5000)
 fresh()
 assert E("lv()")=='abcn'+'f'*12,E("lv()")
 for w in (320,390,768,1024,1440,1920):
  t.set_viewport_size(dict(width=w,height=844));t.wait_for_timeout(120)
  bad=E("""()=>{const o=[],R=e=>e.getBoundingClientRect(),sc=R($('.jmScene')),S=$$('.jmStop'),hit=(a,b)=>a.left<b.right-1&&a.right>b.left+1&&a.top<b.bottom-1&&a.bottom>b.top+1
   if(document.documentElement.scrollWidth>innerWidth)o.push('overflow')
   for(const x of S){const r=R(x);if(r.width<44||r.height<44)o.push('target '+x.dataset.w);if(r.left<sc.left||r.right>sc.right||r.top<sc.top||r.bottom>sc.bottom)o.push('outside '+x.dataset.w)
    if(hit(R($('.jmShip')),R($('span',x))))o.push('ship over '+x.dataset.w)
    for(const y of S)if(x!==y&&hit(R(x),R(y)))o.push(x.dataset.w+' hits '+y.dataset.w)}
   for(const e of $$('.jMap :is(p,span,h3,button)'))if(e.offsetWidth&&parseFloat(getComputedStyle(e).fontSize)<14)o.push('small '+e.textContent)
   return o}""")
  assert not bad,(w,bad)
 # الضغط بلوحة المفاتيح: وصف المنزلة ثم نقاط الأسبوع في سجلّي.
 t.focus('.jmStop[data-w="2"]');t.keyboard.press('Enter')
 assert 'منزلة قوية' in t.inner_text('#qcap') and E("!$('#qlog').hidden&&!$('#jLog').open")
 t.click('#qlog')
 assert E("$('#jLog').open&&document.activeElement.dataset.jweek==='2'&&$('#jWeek h3').textContent===wLabel(2)")
 t.click('.jmStop[data-w="9"]')
 assert 'قادمة' in t.inner_text('#qcap') and E("$('#qlog').hidden")
 # أسبوع مرصود لم يُعلن بعد يظهر «قادمة»، ولا يتغيّر شيء في الصفحة بتغيّر درجته.
 E("()=>{S.raw.meta.upTo=2;again()}");fresh()
 assert E("lv()")=='ab'+'f'*14
 one=E("$('.jMap').outerHTML")
 E("()=>{const k=items().find(i=>i.cat==='hal').k;S.raw.w3.s0={[k]:itemMax(items().find(i=>i.k===k))};again()}");fresh()
 assert E("$('.jMap').outerHTML")==one
 # إخفاء النتائج يزيل الخريطة كلها.
 E("()=>{S.raw.meta.hide=true;again()}");t.wait_for_function("!!$('.journey.waiting')",timeout=5000)
 assert E("!$('.jMap')&&!$('.jmStop')&&!$('.jmShip')")
 # أطوال ترم مختلفة.
 for n in (1,3,4,5,12,20):
  E("n=>{S.raw.meta.hide=false;S.raw.meta.upTo=0;S.raw.meta.weeks=n;again()}",n);fresh()
  assert E("$$('.jmStop').length")==n and 'NaN' not in E("$('.jMap').outerHTML")
 assert not errors,errors
 # الحركة: مرة واحدة لكل أسبوع، ولا شيء عند تقليل الحركة.
 E("()=>{S.raw.meta.weeks=16;again()}");fresh()
 assert E("$('.jmShip').getAnimations().length")==0
 t.emulate_media(reduced_motion='no-preference')
 E("()=>{Object.keys(localStorage).filter(k=>k.startsWith('majrah-map-')).forEach(k=>localStorage.removeItem(k));again()}");fresh()
 t.wait_for_function("$('.jmShip').getAnimations().length===1",timeout=5000)
 E("()=>again()");fresh();t.wait_for_timeout(300)
 assert E("$('.jmShip').getAnimations().length")==0
 assert not errors,errors
 print('ok')
