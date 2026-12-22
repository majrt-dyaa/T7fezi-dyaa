"""ترحيل تلقائي وتغيير المتصفح وفك الربط والمعاينة بلا كتابة."""
from real import *
from playwright.sync_api import expect
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 t.set_default_timeout(10000)
 def ready():
  t.wait_for_timeout(500);E("$('.sp-skip')?.click()")
 assert E("JSON.parse(localStorage['majrah-term-demo-v3']).claims.s0.uid==='demo-device'")
 E("""()=>{localStorage['majrah-term-demo-v3-device']='second';localStorage.removeItem('majrah-term-sess')}""")
 t.goto('http://localhost/term.html?demo&guest#join');ready()
 E("Store.setSecret('g1','123456')")
 t.click('[data-go="join/g1"]');t.fill('#pinx','123456')
 t.click('[data-passenger="s0"]');t.click('#claimYes')
 expect(t.locator('#claimError')).to_contain_text('جهاز آخر')
 t.click('#dlg [data-close]');t.on('dialog',lambda d:d.accept())
 t.click('#view [data-act="logout-g"]');t.click('#stf')
 t.wait_for_selector('.adm')
 E("go('admin/students')")
 t.click('.seats summary');t.click('[data-free="s0"]')
 expect(t.locator('[data-free=s0]')).to_have_count(0)
 t.click('[data-card=s0] summary');t.click('[data-viewas=s0]');t.wait_for_selector('.journey')
 assert E("sess().va&&!JSON.parse(localStorage['majrah-term-demo-v3']).claims.s0")
 t.click('[data-act=vaexit]');t.wait_for_selector('.adm')
 E("async()=>{await Store.logout();go('join')}")
 t.click('[data-go="join/g1"]');t.fill('#pinx','123456');t.click('[data-passenger="s0"]');t.click('#claimYes')
 t.wait_for_selector('#boardNow')
 assert E("JSON.parse(localStorage['majrah-term-demo-v3']).claims.s0.uid==='second'")
 assert E("!!$('[data-ticket-rank]')")
 E("Store.merge('meta',{hide:true})");assert E("!$('[data-ticket-rank]')")
 assert not errors,errors
 print('migration, conflict, unlink, preview, rebind and hide ok')
