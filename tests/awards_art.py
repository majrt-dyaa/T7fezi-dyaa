"""الأوسمة المرسومة: رسم لكل وسام، والشروط كما هي، والأسطوري يبقى سرّيًا، والعرض في رحلتي وتقرير ولي الأمر والشهادة والإشعار."""
from real import *
OLD=['أول إطلاق','الحضور الذهبي','كاتب المجرة','الفائدة المضيئة','نجم الأسبوع','الأسبوع الكامل','المذنّب','الشعلة الخالدة','قاعة الأبطال','المُتقن','راسخ الحفظ','صاحب الهمّة','الثبات','العزيمة','العودة الكبرى','بطل الموسم','الكوكب الكامل','قلم المسار','الشهاب الثاقب']
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 assert E("Medal.names")==OLD
 assert E("Medal.names.concat('وسام أسطوري').every(n=>Medal.svg(n,1).includes('viewBox'))") and E("Medal.svg('اسم غير معروف',1)")==''
 # الرسم ثابت بين مرة وأخرى حتى لا تُعاد الصفحة بلا تغيير، ومراجعه موجودة مرة واحدة
 assert E("Medal.names.every(n=>Medal.svg(n,1)===Medal.svg(n,1))") and E("['mdC','mdL','mdCu','mdAu'].every(i=>document.querySelectorAll('#'+i).length===1)")
 # كل رسم مختلف عن غيره
 assert E("new Set(Medal.names.map(n=>Medal.svg(n,1).replace(/md\\d+/g,''))).size")==19
 names=E("badges('s0').map(b=>b[1])");assert len(names)==19 and names[:16]==OLD[:16]
 assert all(E("n=>!!Medal.svg(n,0)",n) for n in names)
 for w in (320,390,768,1280):
  t.set_viewport_size({'width':w,'height':844});E("()=>{setSess({g:'g1',sid:'s0'});location.hash='me';emit()}");t.wait_for_timeout(700)
  E("()=>{$('#jLog').open=true;$('#jAwards').open=true}");t.wait_for_timeout(150)
  r=E("""()=>{const B=badges('s0'),d=$$('#jAwards .badges>div');return{n:d.length,art:d.every(x=>x.querySelectorAll('svg.md').length===1),
   on:d.every((x,i)=>x.classList.contains('on')===!!B[i][3]&&x.querySelector('.md').classList.contains('on')===!!B[i][3]),
   text:d.every((x,i)=>x.querySelector('strong').textContent===B[i][1]&&x.querySelector('small').textContent===B[i][2]),
   box:d.every(x=>{const m=x.querySelector('.md').getBoundingClientRect(),o=x.getBoundingClientRect();return m.width===72&&m.left>=o.left&&m.right<=o.right}),
   hidden:$$('#jAwards svg.md').every(x=>x.getAttribute('aria-hidden')==='true'),wide:document.documentElement.scrollWidth>innerWidth}}""")
  assert r=={'n':19,'art':True,'on':True,'text':True,'box':True,'hidden':True,'wide':False},(w,r)
 # الأسطوري غير المكتسب بلا اسم ولا رسم يكشفه
 sec=E("$$('#jAwards .badges>.lg:not(.on)').map(x=>x.innerHTML.replace(/md\\d+/g,''))");assert sec and len(set(sec))==1 and not any(n in sec[0] for n in OLD[16:])
 # تقرير ولي الأمر: اللقطة لا تتغيّر صيغتها، ولقطة قديمة برمز مجهول تبقى تعمل
 snap=E("parentSnap(sOf('s0')).badges");assert [set(x) for x in snap]==[{'e','n','on'}]*19
 E("()=>{const d=parentSnap(sOf('s0'));d.badges.push({e:'🧪',n:'وسام قديم',on:1},['📖','المُتقن',1]);PAR={t:'x',st:'ok',d};const x=document.createElement('div');x.id='pp';x.innerHTML=vParent('x');document.body.append(x)}")
 assert E("$$('#pp .badges>div').length")==21 and E("$$('#pp .badges svg.md').length")==20 and E("$$('#pp .badges>div')[19].querySelector('b').textContent")=='🧪'
 # الشهادة: المكتسب فقط
 c=E("()=>{const x=document.createElement('div');x.id='cc';x.innerHTML=certHTML(sOf('s0'));document.body.append(x);return[x.querySelectorAll('.bdg svg.md.on').length,x.querySelectorAll('.bdg svg.md').length,badges('s0').filter(b=>b[3]).length]}")
 assert c[0]==c[1]==c[2]>0,c
 E("()=>{for(const i of ['pp','cc'])document.getElementById(i).remove()}")
 # إشعار وسام جديد يعرض رسمه
 E("()=>{const k=JSON.stringify(['majarra-awards',M().name,M().start,'s0']);LS.set(k,badges('s0').filter(b=>b[3]).map(b=>b[1]).slice(1));location.hash='galaxy'}");t.wait_for_timeout(400)
 E("location.hash='me'");t.wait_for_selector('#jAward svg.md.on');assert 'أول إطلاق' in E("$('#jAward').textContent")
 assert not errors,errors
 b.close();print('awards art ok')
