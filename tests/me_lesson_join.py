"""رحلتي والسبورة والدخول: سلّم الرتب، والكتابة على الورقة، ولا يضيع النص عند وصول تحديث، ولا أثر للنتائج عند الإخفاء."""
from real import *
OV="""()=>{const bad=[];if(document.documentElement.scrollWidth>innerWidth)bad.push('overflow')
 for(const e of $$('#view :is(h2,h3,b,strong,p,small,span,button,a)')){const q=e.getBoundingClientRect();if(q.width&&!e.closest('.jBars,.badges')&&(q.left<-1||q.right>innerWidth+1))bad.push(e.textContent.slice(0,30))}
 const c=$('.jHero .jCompass'),h=$('.jHero .stageFront');if(c)for(const e of $$('.jHero :is(h2,h3,.jName,.jPoints,.rankPath p,.rankPath li>*)')){const g=document.createRange();g.selectNodeContents(e);const a=g.getBoundingClientRect(),b=c.getBoundingClientRect()
  if(a.width&&a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top)bad.push('compass × '+e.textContent);if(a.width&&a.bottom>h.getBoundingClientRect().top+30)bad.push('dune × '+e.textContent)}
 return bad}"""
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+900000;window.upd=n=>{history.replaceState(null,'','#'+n);MCACHE.v=null;MEMO={};RENDER()}
 S.raw.wall={list:[{id:'l1',t:'الدرس العلمي: فضل طلب العلم والعمل به',cat:'درس علمي',at:Date.now()},{id:'tr',t:'لقاء',tr:'shar',at:Date.now()}]}
 S.raw.meta.benApprove=true;S.ben=S.benLive=[{id:'b1',s:'s1',n:'محمد',g:'g2',l:'l1',txt:'فائدة <i>أولى</i>',ok:true,at:1},{id:'b2',s:'s0',n:'سالم',g:'g1',l:'l1',txt:'فائدتي',by:Store.myUid(),at:2},{id:'b3',s:'s2',n:'عبدالله',g:'g3',l:'l1',txt:'معلّقة لغيري',by:'x',at:3}]}""")
 # الاسم الطويل وكل الرتب
 E("()=>{S.raw.students.list[0].n='عبدالرحمن بن عبدالعزيز العبدالسلام';G()[0].n='مجموعة عبدالعزيز العبدالسلام'}")
 for v in (0,30,70,100,160,250,300):
  E("v=>{for(let j=1;j<=4;j++)S.raw['w'+j].s0={trip:v};upd('me')}",v)
  o=E("()=>{const T=sTotal('s0'),R=RANKS(),i=R.findLastIndex(x=>x[0]<=T);return {here:$$('.rankPath li').findIndex(x=>x.matches('.here')),i,at:+$('.rankPath').style.getPropertyValue('--at'),n:R.length-1,p:$('.rankPath p').textContent}}")
  assert o['here']==o['i'] and o['i']/o['n']-1e-3<=o['at']<=min(1,(o['i']+1)/o['n'])+1e-3 and ('أعلى' in o['p'])==(o['i']==o['n']),(v,o)
  for w in (320,390,759,768,1024,1440):t.set_viewport_size(dict(width=w,height=900));x=E(OV);assert not x,(v,w,x)
 # السبورة
 E("upd('lesson/l1')")
 for w in (320,390,1440):t.set_viewport_size(dict(width=w,height=900));x=E(OV);assert not x,(w,x)
 txt=E("$('.wallQuotes').innerText");assert 'أولى' in txt and '<i>' in txt and 'بانتظار اعتماد' in txt and 'معلّقة لغيري' not in txt,txt
 t.fill('#benT','نص لم يُنشر بعد '*22);h=E("$('#benT').offsetHeight");assert h>=E("$('#benT').scrollHeight") and 'بقي' in E("$('#benN').textContent")
 E("emit()");t.wait_for_timeout(300);assert E("$('#benT')&&$('#benT').value.length>300"),'draft lost'
 E("()=>{S.raw.students.list[0].tr='x';upd('lesson/tr')}");assert E("!$('#benT')&&!!$('.lessonNote')")
 # الإخفاء
 E("()=>{S.raw.meta.hide=true;upd('me')}");assert E("!$('.rankPath')&&!/نقطة/.test($('.jHero').textContent)&&$('.jHero').textContent.includes('بانتظار الإعلان')")
 for w in (320,1440):t.set_viewport_size(dict(width=w,height=900));assert not E(OV)
 # أدوات المشرف باقية
 E("()=>{S.staff={role:'owner',uid:'demo',n:'مدير'};upd('lesson/l1')}");assert E("$$('[data-feat]').length===3&&$$('[data-bhide]').length===3&&$$('[data-bok]').length===2")
 assert not errors,errors
 print('me, lesson, join ok')
