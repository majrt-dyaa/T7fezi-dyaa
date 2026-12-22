from real import *
from playwright.sync_api import expect

with sync_playwright() as p:
 b=launch(p)
 t=setup(b)
 t.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 t.evaluate("S.raw.groups={list:G().map(g=>g.id==='g1'?{...g,sup:'المشرف: أ. إياد'}:g)};history.replaceState(null,'','#group/g1');RENDER()")
 for width in (320,390,1440):
  t.set_viewport_size(dict(width=width,height=844))
  panel=t.locator('.shuttleDetail[data-published]')
  expect(panel.locator('.shuttleNext')).to_contain_text('المحطة التالية')
  expect(panel.locator('.shuttleNext')).to_contain_text('باقٍ')
  expect(panel.locator('.shuttleNext [role=progressbar]')).to_be_visible()
  assert 'المشرف المشرف' not in panel.inner_text()
  assert t.evaluate("$('.shuttleReadout').textContent.includes(fmt(gStats('g1').win))")
  assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
  t.evaluate("async()=>{await Store.merge('meta',{hide:true})}")
  expect(panel).to_have_count(0)
  expect(t.locator('.shuttleDetail')).to_contain_text('تنتظر الإعلان')
  assert t.locator('[role=progressbar]').count()==0
  t.locator('.shuttleDetail button').click()
  expect(t.locator('#dlg')).to_be_visible()
  t.keyboard.press('Escape')
  t.evaluate("async()=>{await Store.merge('meta',{hide:false})}")
  expect(panel).to_be_visible()
 t.evaluate("S.staff={role:'owner'};setSess(null);RENDER()")
 expect(t.locator('#gw')).to_be_visible()
 t.evaluate("setSess({g:'g1',sid:'s0',va:1});RENDER()")
 expect(t.locator('.shuttleDetail')).to_be_visible()
 t.evaluate("async()=>{await Store.merge('meta',{hide:true})}")
 expect(t.locator('.shuttleDetail')).to_contain_text('تنتظر الإعلان')
 assert not errors,errors
 print('shuttle detail ok')
