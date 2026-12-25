from real import *
from playwright.sync_api import expect
with sync_playwright() as p:
 b=launch(p);t=b.new_page(viewport=dict(width=390,height=844),reduced_motion='reduce')
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.set_default_timeout(8000)
 doc=(Path(__file__).resolve().parents[1]/'term.html').read_text()
 t.route('**/*',lambda r:r.fulfill(content_type='text/html',body=doc) if r.request.is_navigation_request() else r.abort())
 t.goto('http://localhost/term.html?demo&guest#join')
 t.wait_for_timeout(350);E=t.evaluate;E("$('.sp-skip')?.click()")
 t.get_by_role('button',name='مركبة العطاء').press('Enter')
 pin=t.get_by_role('textbox',name='اكتب الرمز الذي أعطاك إياه مشرفك')
 expect(pin).to_be_focused()
 t.keyboard.type('123456')
 t.get_by_role('searchbox').fill('سالم')
 t.get_by_role('button',name='سالم').press('Enter')
 t.keyboard.press('Escape')
 expect(t.locator('#dlg')).not_to_be_visible()
 t.get_by_role('button',name='سالم').press('Enter')
 t.get_by_role('button',name='نعم، هذا أنا').press('Enter')
 t.wait_for_selector('#boardNow')
 assert E("getComputedStyle($('.ticket')).animationName==='none'")
 # وصول تحديث لا يستبدل الزر تحت إصبع الطالب
 E("()=>{$('#boardNow').dataset.same=1;emit()}");t.wait_for_timeout(200);assert E("$('#boardNow').dataset.same==='1'")
 t.locator('#boardNow').press('Enter');t.locator('.flBio [href="#me"]').press('Enter')
 t.wait_for_selector('.journey')
 assert not errors,errors
 print('keyboard ok')
