"""الانطلاقة تظهر مع كل دخول للموقع، ولا تُعاد عند التحديث أو الرجوع.
الصاروخ مكتوب في منتصف الملف، والمتصفح قد يرسمه قبل وصول بقية الصفحة.
نقيس حالته في تلك اللحظة نفسها بسكربت يُحقن بعده مباشرة."""
from real import launch,sync_playwright,Path
ROOT=Path(__file__).resolve().parents[1]
DOC=(ROOT/'term.html').read_text()
END='<button class="sp-skip" type="button">تخطّي ⏭</button>\n</div>'
assert DOC.count(END)==1
PROBE=DOC.replace(END,END+"<script>window.__sp=getComputedStyle(document.getElementById('splash')).display</script>")

STATE="({mid:window.__sp,now:!!document.querySelector('#splash:not(.off)')})"
def context(b,motion='no-preference'):
 c=b.new_context(viewport={'width':820,'height':1180},reduced_motion=motion)
 c.route('**/*',lambda r:r.fulfill(content_type='text/html',body=PROBE if 'term.html' in r.request.url else '<p>x') if r.request.is_navigation_request() else r.abort())
 return c
def look(t):
 t.wait_for_timeout(500);return t.evaluate(STATE)
URL='http://localhost/term.html?demo'
shown=lambda r:r['mid']!='none' and r['now']
hidden=lambda r:r['mid']=='none' and not r['now']
err=[]
with sync_playwright() as p:
 b=launch(p)
 c=context(b);t=c.new_page();t.on('pageerror',lambda e:err.append(str(e)))
 t.goto(URL);r=look(t);assert shown(r),('أول دخول',r)
 t.reload();r=look(t);assert hidden(r),('التحديث لا يعيدها',r)
 t.goto('http://localhost/other');t.goto(URL);r=look(t);assert shown(r),('دخول جديد في نفس اللسان',r)
 t.goto('http://localhost/other');t.go_back();r=look(t);assert hidden(r),('الرجوع لا يعيدها',r)
 t.close();t2=c.new_page();t2.on('pageerror',lambda e:err.append(str(e)))
 t2.goto(URL+'#board');r=look(t2);assert shown(r),('لسان جديد على جهاز سبق دخوله',r)
 t2.locator('.sp-skip').click();t2.wait_for_function("!document.querySelector('#splash')")
 t2.evaluate("location.hash='wall'");r=look(t2);assert not r['now'],('التنقل داخل الموقع',r)
 t2.close();t3=c.new_page();t3.goto(URL+'#p/x');r=look(t3);assert hidden(r),('رابط ولي الأمر',r)
 c.close()
 c=context(b,'reduce');t=c.new_page();t.goto(URL);r=look(t);assert hidden(r),('تقليل الحركة',r)
 assert not err,err
 print('intro entry ok')
