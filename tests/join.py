"""تشغيل محلي مع بيانات تجريبية فقط."""
from real import *
from playwright.sync_api import expect
with sync_playwright() as p:
 b=launch(p)
 for w in (320,390,1440):
  t=b.new_page(viewport=dict(width=w,height=800),reduced_motion='reduce')
  t.on('pageerror',lambda e:errors.append(str(e)))
  t.set_default_timeout(5000)
  doc=(Path(__file__).resolve().parents[1]/'term.html').read_text()
  t.route('**/*',lambda r:r.fulfill(content_type='text/html',body=doc) if r.request.is_navigation_request() else r.abort())
  t.goto('http://localhost/term.html?demo&guest#board')
  E=t.evaluate
  def ready():
   t.wait_for_timeout(350);E("document.querySelector('.sp-skip')?.click()")
  ready()
  assert E("S.locked&&!ST().length&&!$('.honorList')")
  t.click('[data-go="join/g1"]');t.fill('#pinx','١٢٣٤')
  assert t.is_disabled('#lgo')
  t.fill('#pinx','٠٠٠٠٠٠');expect(t.locator('#pinError')).to_contain_text('لا يطابق')
  assert E("$('#pinx').value==='000000'&&$('#pinx').selectionEnd-$('#pinx').selectionStart===6")
  t.go_back();t.click('[data-go="join/g1"]')
  for n in range(2,6):
   t.fill('#pinx',str(n)*6);t.wait_for_function('n=>JSON.parse(sessionStorage.joinAttempts).count===n',arg=n)
  t.reload();ready();expect(t.locator('#pinx')).to_be_disabled()
  E("sessionStorage.joinAttempts=JSON.stringify({count:5,until:Date.now()-10})")
  t.reload();ready()
  def login():
   t.fill('#pinx','١٢٣٤٥٦');t.wait_for_selector('[data-passenger]')
  def choose(i):
   t.click('[data-passenger="'+i+'"]');t.click('#claimYes')
  login();choose('demo1');t.click('#boardNow');t.wait_for_selector('.studentFlight');t.click('.flBio [href="#me"]');t.wait_for_selector('.journey')
  assert E("sess().sid==='demo1'")
  t.reload();ready();t.wait_for_selector('.journey')
  t.on('dialog',lambda d:d.accept())
  t.click('#who');t.click('#dlg [data-act="logout-g"]');t.wait_for_selector('[data-go="join/g1"]')
  assert E("!rawSess()&&!ST().length")
  t.click('[data-go="join/g1"]');login();choose('demo2');t.click('#boardNow');t.wait_for_selector('.studentFlight');t.click('.flBio [href="#me"]')
  t.wait_for_selector('.journey')
  assert E("sess().sid==='demo2'&&document.documentElement.scrollWidth<=innerWidth")
  print(w,'ok');t.close()
 assert not errors,errors
