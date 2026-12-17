from real import *
from playwright.sync_api import expect

with sync_playwright() as p:
 b=launch(p);t=setup(b)
 t.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 E=t.evaluate
 E("""async()=>{await Store.put('hall',{list:[{y:'١٤٤٦',t:'أرشيف تجريبي',champ:'مكوك تجريبي',stars:['رائد تجريبي'],at:1}]})
  history.replaceState(null,'','#log');RENDER()}""")
 E("async()=>{await Store.merge('meta',{upTo:3})}")
 expect(t.locator('#archive-week-4')).to_have_count(0)
 for width in (320,390,1440):
  t.set_viewport_size(dict(width=width,height=844))
  assert E("$$('.archiveEntry').map(x=>+x.id.split('-').pop()).join()===released().filter(w=>w<=curWeek()).reverse().join()")
  assert E("getComputedStyle($('.archivePage .skyTitle')).position==='static'")
  assert E("document.documentElement.scrollWidth<=innerWidth")
  button=t.locator('[data-log-week]').last
  week=button.get_attribute('data-log-week')
  button.click()
  expect(t.locator('#archive-week-'+week)).to_be_focused()
  E("async()=>{await Store.merge('meta',{hide:true});if($('[data-log-results]'))throw Error('بقيت نتائج السجل')}")
  expect(t.locator('#archive-weeks').locator('..')).to_contain_text('بعد إعلان المشرف')
  expect(t.locator('.archiveHall')).to_contain_text('أرشيف تجريبي')
  E("async()=>{await Store.merge('meta',{hide:false})}")
  expect(t.locator('.archiveEntry').first).to_be_visible()
 E("S.staff={role:'owner'};setSess({g:'g1',sid:'s0',va:1});RENDER()")
 E("async()=>{await Store.merge('meta',{hide:true})}")
 expect(t.locator('.archiveEntry')).to_have_count(0)
 E("setSess(null);RENDER()")
 expect(t.locator('.archiveEntry').first).to_be_visible()
 assert not errors,errors
 print('galaxy log ok')
