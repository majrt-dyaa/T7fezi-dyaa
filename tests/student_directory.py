from real import *
from playwright.sync_api import expect

with sync_playwright() as p:
 b=launch(p)
 t=setup(b,staff=True)
 t.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 t.evaluate("""()=>{S.staff={role:'owner',uid:'demo',n:'مدير تجريبي'}
 history.replaceState(null,'','#admin/students');RENDER()}""")
 name='عبدالله بن عبدالعزيز القحطاني'
 vis="$$('.studentCard').filter(c=>c.offsetHeight).map(c=>c.dataset.card)"
 # القائمة مطوية، والبحث يشمل كل المكوكات دون اعتبار الهمزات
 assert t.evaluate(vis)==t.evaluate("members(stG).map(s=>s.id)") and t.evaluate("$$('.studentCard[open]').length")==0
 t.fill('#stFind','احمد');assert t.evaluate(vis)==t.evaluate("ST().filter(s=>norm(s.n).includes('احمد')).map(s=>s.id)")
 t.fill('#stFind','ززز');expect(t.locator('#stNone')).to_be_visible();t.fill('#stFind','')
 t.locator('[data-card=s0] summary').press('Enter');t.evaluate("()=>{document.activeElement.blur();RENDER()}")
 assert t.evaluate("$('[data-card=s0]').open"),'يبقى مفتوحًا بعد التحديث'
 for width in (320,390,1440):
  t.set_viewport_size(dict(width=width,height=900))
  heading=t.locator('.studentCard h3').first
  assert heading.evaluate("(h) => !['sticky','fixed'].includes(getComputedStyle(h.parentElement).position)")
  selected=t.locator('.studentGroups [aria-current=true]')
  expect(selected).to_have_count(1)
  background="el => getComputedStyle(el).backgroundColor"
  assert selected.evaluate(background)!=t.locator('.studentGroups [aria-current=false]').first.evaluate(background)
  assert t.evaluate("document.querySelector('[data-sn=s0]').getBoundingClientRect().width")>=200
  assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 t.fill('[data-sn=s0]',name)
 t.select_option('[data-str=s0]','shar')
 t.click('[data-ssave=s0]')
 expect(t.locator('.studentCard h3').first).to_have_text(name)
 t.click('.seats summary')
 expect(t.locator('.seats li').first).to_contain_text('غير مربوط')
 t.set_viewport_size(dict(width=390,height=900))
 if __import__('os').environ.get('DIRECTORY_SCREENSHOT'):
  t.screenshot(path=__import__('os').environ['DIRECTORY_SCREENSHOT'])
 t.on('dialog',lambda d:d.accept())
 t.click('[data-sarch=s0]')
 expect(t.locator('[data-sn=s0]')).to_have_count(0)
 t.get_by_text('المؤرشفون',exact=False).click()
 t.click('[data-sun=s0]')
 expect(t.locator('[data-sn=s0]')).to_have_value(name)
 t.click('[data-viewas=s0]')
 expect(t.locator('.journey')).to_be_visible()
 assert t.evaluate("sess().va&&sOf('s0').tr==='shar'")
 assert not errors,errors
 print('directory ok')
