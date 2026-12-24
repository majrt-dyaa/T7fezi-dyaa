"""تقدّم المكوك منذ آخر زيارة: يظهر مع الزيادة فقط، ولا يُعرض النقص، ولا يُحفظ إلا مسافة المكوك."""
from real import *
KEY="JSON.stringify(['majarra-ship',M().name,M().start,'s0'])"
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 to=E("r1(ranked().find(x=>x.id==='g1').win)");n=E("ranked().find(x=>x.id==='g1').win")
 def visit(old,extra='',motion='reduce'):
  # زيارة جديدة: نفرّغ ذاكرة الصفحة ونكتب ما حفظه الجهاز
  t.emulate_media(reduced_motion=motion);E("()=>{trip=null;clearTimeout(tripTimer);S.staff=null;S.raw.meta.hide=false;go('board')}");t.wait_for_timeout(150)
  E("([k,x])=>{x===null?localStorage.removeItem(k):LS.set(k,x)}",[E(KEY),old]);E("()=>{MCACHE.v=null;MEMO={};%s;go('galaxy')}"%extra);t.wait_for_selector('.studentFlight');t.wait_for_timeout(250)
 saved=lambda:E("LS.get("+KEY+")");note=lambda:E("$('.flNote').innerText");gain=lambda:E("!!$('.flGain')")
 old=lambda km,**k:dict({'g':'g1','km':km,'w':4},**k)
 still=lambda:E("$('.flShip').getAttribute('transform')")
 # الزيارة الأولى: لا رسالة، وتُحفظ البداية بعد الاستقرار
 visit(None);final=still();assert not gain() and saved() is None
 t.wait_for_timeout(6200);assert saved()==old(to),saved()
 # لا تغيير
 visit(old(to));assert not gain()
 # زيادة داخل المحطة نفسها، وزيادة بمحطة جديدة
 D=E("DEST()");i=E("Flight.stage(%s).idx"%n);assert 0<i<8
 visit(old(D[i][0]+1));assert gain() and 'وصلتم' not in note() and 'منذ آخر زيارة' in note() and saved()==old(to) and still()==final
 visit(old(D[i][0]-5));assert 'وصلتم '+D[i][1] in note() and E("AR(Math.round(%s))"%(to-D[i][0]+5)) in note()
 E("RENDER()");assert gain(),'تبقى الرسالة في الزيارة نفسها'
 visit(old(to));assert not gain() and 'نسبة الحضور' in note(),'الزيارة التالية تعيد الشرح'
 # النقص لا يظهر. وتحميل أسابيع أقل لا يُحفظ
 visit(old(to+50));assert not gain() and still()==final;t.wait_for_timeout(6200);assert saved()==old(to)
 visit(old(to+50,w=5));t.wait_for_timeout(6200);assert saved()==old(to+50,w=5)
 # تغيير المكوك، والنتائج المخفية، ومعاينة المشرف
 visit(old(1,g='g2'));assert not gain()
 visit(old(1),"S.raw.meta.hide=true");assert not gain() and not E("!!$('.flShip')") and saved()==old(1)
 visit(old(1),"S.staff={role:'owner',uid:'demo',n:'مدير'};setSess({g:'g1',sid:'s0',va:1})");assert not gain() and saved()==old(1);E("setSess({g:'g1',sid:'s0'})")
 # الحركة: من الموضع القديم إلى الجديد، ولا رقم خارج المدى، وتُستكمل بعد إعادة الرسم
 for start in (D[i][0]+1,D[i-1][0]+10,0):
  E("()=>{window.__k=[];window.__w=new MutationObserver(()=>{const b=$('.flCap b');if(b)__k.push(b.textContent)});__w.observe($('#view'),{childList:true,subtree:true,characterData:true})}")
  visit(old(start),motion='no-preference');assert E("$('.flScene').classList.contains('moving')") and still()!=final
  t.wait_for_timeout(700);E("RENDER()");assert E("$('.flScene').classList.contains('moving')"),'تُستكمل ولا تبدأ من جديد'
  t.wait_for_selector('.flGain');assert still()==final and not E("$('.flScene').classList.contains('moving')") and E("$$('.flLeg').length===1&&!$('.flLeg').hasAttribute('transform')")
  assert E("$('.flCap b').textContent===fmt(%s)+' كم'"%n)
  E("__w.disconnect()")
 # مغادرة الصفحة أثناء الحركة
 visit(old(0),motion='no-preference');E("go('me')");t.wait_for_timeout(600);assert E("!$('.flScene')")
 # العروض: لا تمرير أفقي، والرسالة داخل الشاشة
 for w in (320,390,768,1440):
  t.set_viewport_size(dict(width=w,height=850));visit(old(D[i][0]-5));assert E("document.documentElement.scrollWidth<=innerWidth&&(r=>r.left>=0&&r.right<=innerWidth)($('.flGain').getBoundingClientRect())"),w
 assert not errors,errors
 print('ship progress ok')
