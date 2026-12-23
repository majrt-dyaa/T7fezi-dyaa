"""الانطلاقة: ترتيب المشاهد، والتخطي، وتأجيل الخريطة، والنجوم تصير مكوكات، وإقلاع مكوك الطالب إلى موضعه."""
from real import *
DOC=(Path(__file__).resolve().parents[1]/'term.html').read_text()
def page(b,url,motion='no-preference',w=390,h=844):
 t=b.new_page(viewport=dict(width=w,height=h),reduced_motion=motion);t.set_default_timeout(20000)
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.route('**/*',lambda r:r.fulfill(content_type='text/html',body=DOC) if r.request.is_navigation_request() else r.abort())
 t.add_init_script("""window.__c=[];document.addEventListener('DOMContentLoaded',()=>{const s=document.querySelector('#splash');if(s)new MutationObserver(()=>__c.push(s.className)).observe(s,{attributes:true,attributeFilter:['class']})})""")
 t.goto('http://localhost/term.html'+url);return t
with sync_playwright() as p:
 b=launch(p)
 # العرض كاملًا على بوابة الدخول
 t=page(b,'?demo&guest#join');E=t.evaluate
 t.wait_for_function("__c.includes('cd')")
 assert E("introBusy&&!$('#gal')"),'المجرة لا تُجهَّز أثناء العرض'
 assert E("!!$('.sp-ship .sp-jet')&&$('.sp-skip').getBoundingClientRect().height>=44")
 # العدد يُقرأ لحظة ظهور النجوم، لأن الطبقة تزول بعد أقل من ثانيتين
 n=t.wait_for_function("$$('.flyLayer .fs').length").json_value();assert n==E("$$('.docks button').length"),'نجمة لكل مكوك'
 t.wait_for_function("!$('#splash')&&!$('.flyLayer')")
 order=E("__c.map(x=>x.trim())");want=['cd','cd ign','cd ign go','cd ign go ttl','cd ign go ttl lgshow']
 at=[order.index(x) for x in want];assert at==sorted(at),order
 assert E("!introBusy&&getComputedStyle($('header .brand img')).visibility==='visible'")
 t.wait_for_function("$$('.docks svg').every(x=>getComputedStyle(x).opacity==='1')")
 t.close()
 # التخطي لا يترك طبقات، والصفحة تكتمل بعده
 t=page(b,'?demo#galaxy');E=t.evaluate;t.wait_for_timeout(400);t.locator('.sp-skip').click()
 t.wait_for_function("!$('#splash')");assert E("!introBusy&&!$('.flyLayer')&&!$('#smapSlot')")
 t.close()
 # إقلاع الطالب، ومع تقليل الحركة ينتقل مباشرة إلى الوجهة نفسها
 for motion in ('no-preference','reduce'):
  t=page(b,'?demo&guest#join/g1',motion);E=t.evaluate;t.wait_for_timeout(400);E("$('.sp-skip')?.click()");t.wait_for_function("!$('#splash')")
  t.fill('#pinx','123456');t.click('[data-passenger]');t.click('#claimYes');t.wait_for_selector('#boardNow')
  t.click('#boardNow')
  if motion=='reduce':assert E("!$('.flyLayer')&&location.hash==='#galaxy'")
  else:
   assert E("lifting&&!!$('.flyLayer .fShip')")
   E("liftOff($('#boardNow')||$('body'))");assert E("$$('.flyLayer').length===1"),'ضغطتان لا تطلقان مكوكين'
  t.wait_for_selector('.studentFlight');t.wait_for_function("!$('.flyLayer')&&!lifting&&!introBusy")
  assert E("""location.hash==='#galaxy'&&getComputedStyle($('.flScene [href="#fl-shuttle"]')).visibility==='visible'""")
  assert E("document.documentElement.scrollWidth<=innerWidth")
  t.close()
 # الخطوة القادمة ظاهرة في أول شاشة، ونجمة المتصدر لا تلامس سطر العنوان
 t=setup(b)
 assert t.evaluate("$('.studentFlight .nstep').getBoundingClientRect().bottom<$('#botnav').getBoundingClientRect().top"),'الخطوة القادمة'
 t.set_viewport_size(dict(width=1440,height=900));t.evaluate("go('board')");t.wait_for_selector('.northStar')
 gap=t.evaluate("$('.northStar').getBoundingClientRect().top-Math.max(...$$('.honorStage .skyTitle, .honorStage .skyTitle *').map(x=>x.getBoundingClientRect().bottom))")
 assert gap>=8,('نجمة المتصدر',gap)
 t.close()
 assert not errors,errors
 print('launch scene ok')
