from real import *
from playwright.sync_api import expect

with sync_playwright() as p:
 b=launch(p);t=setup(b,staff=True)
 t.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 E=t.evaluate
 E("""()=>{S.staff={role:'owner',uid:'demo',n:'مدير تجريبي'}
 history.replaceState(null,'','#admin/qr');RENDER()}""")
 nav=t.locator('.adminNav')
 for width in (320,390,1440):
  t.set_viewport_size(dict(width=width,height=900))
  assert E("$('.adminNav').scrollWidth<=$('.adminNav').clientWidth")
  expect(nav.locator('a[aria-current=page]')).to_have_attribute('href','#admin/qr')
  expect(nav.locator('[data-admin-section=work]')).to_have_attribute('open','')
 # الجوال: سطر واحد لا يدفع المحتوى، ويبقى مفتوحًا مع التحديث ويُغلق بعد الاختيار.
 menu=nav.locator('.adminMenu');sections=nav.locator('.adminSections')
 expect(menu).to_be_hidden();expect(sections).to_be_visible()
 for width in (320,390,768):
  t.set_viewport_size(dict(width=width,height=844))
  E("()=>{location.hash='admin/qr';scrollTo(0,0)}")
  expect(menu).to_have_attribute('aria-expanded','false');expect(sections).to_be_hidden();expect(menu).to_contain_text('الرصد السريع')
  top=E("$('.adm>div').getBoundingClientRect().top+scrollY");print(width,'content top',round(top));assert top<260,(width,top)
  assert E("$('.adminMenu').offsetHeight>=44&&document.documentElement.scrollWidth<=innerWidth")
  menu.click();expect(sections).to_be_visible()
  E('RENDER()');expect(sections).to_be_visible();expect(menu).to_have_attribute('aria-expanded','true')
  assert E("$$('.adminSections :is(summary,a)').filter(x=>x.offsetWidth).every(x=>x.offsetHeight>=44)&&document.documentElement.scrollWidth<=innerWidth")
  menu.focus();t.keyboard.press('Escape');expect(sections).to_be_hidden();expect(menu).to_be_focused()
  menu.press('Enter');nav.locator('[href="#admin/scores"]').click()
  expect(sections).to_be_hidden();expect(menu).to_contain_text('تسجيل الدرجات')
  E("()=>{location.hash='admin/qr'}");expect(menu).to_contain_text('الرصد السريع')
 t.set_viewport_size(dict(width=1440,height=900))
 expect(nav.locator('[href="#admin/auc"]')).to_have_count(0)
 assert E("$$('.adminNav a').map(a=>a.hash.split('/')[1]).sort().join()===ADM.map(x=>x[0]).filter(k=>k!=='auc').sort().join()")
 E("async()=>await Store.merge('meta',{auc:true})")
 expect(nav.locator('[href="#admin/auc"]')).to_have_count(1)
 E("async()=>await Store.merge('meta',{auc:false})")
 expect(nav.locator('[href="#admin/auc"]')).to_have_count(0)
 t.locator('[data-admin-section=people] summary').press('Enter')
 E('RENDER()')
 expect(nav.locator('[data-admin-section=people]')).to_have_attribute('open','')
 nav.locator('[href="#admin/students"]').press('Enter')
 expect(nav.locator('[aria-current=page]')).to_have_attribute('href','#admin/students')
 expect(t.locator('.studentDirectory')).to_be_visible()
 t.go_back()
 expect(nav.locator('[aria-current=page]')).to_have_attribute('href','#admin/qr')
 E("S.staff.role='sup';history.replaceState(null,'','#admin/set');RENDER()")
 assert E("$$('.adminNav a').map(a=>a.hash.split('/')[1]).sort().join()===SUP_TABS.slice().sort().join()")
 expect(nav.locator('[aria-current=page]')).to_have_attribute('href','#admin/dash')
 assert not errors,errors
 print('admin navigation ok')
