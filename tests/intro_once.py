"""المقدمة الصاروخية تظهر في أول زيارة فقط.
الصاروخ مكتوب في منتصف الملف، والمتصفح قد يرسمه قبل وصول بقية الصفحة.
نقيس حالته في تلك اللحظة نفسها بسكربت يُحقن بعده مباشرة."""
from real import launch,sync_playwright,Path
ROOT=Path(__file__).resolve().parents[1]
DOC=(ROOT/'term.html').read_text()
END='<button class="sp-skip" type="button">تخطّي ⏭</button>\n</div>'
assert DOC.count(END)==1
PROBE=DOC.replace(END,END+"<script>window.__sp=getComputedStyle(document.getElementById('splash')).display</script>")

def visit(b,ls=None,ss=None,hash='',motion='no-preference'):
 c=b.new_context(viewport={'width':820,'height':1180},reduced_motion=motion)
 c.route('**/*',lambda r:r.fulfill(content_type='text/html',body=PROBE) if r.request.is_navigation_request() else r.abort())
 c.add_init_script("""(([ls,ss])=>{if(sessionStorage.i)return;sessionStorage.i=1;localStorage.clear()
  for(const [k,v] of Object.entries(ls||{}))localStorage.setItem(k,v)
  for(const [k,v] of Object.entries(ss||{}))sessionStorage.setItem(k,v)})(%s)"""%__import__('json').dumps([ls,ss]))
 t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)))
 t.goto('http://localhost/term.html?demo'+hash)
 t.wait_for_timeout(500)
 r=t.evaluate("({mid:window.__sp,now:!!document.querySelector('#splash:not(.off)'),seen:localStorage.getItem('majrah-intro-seen')})")
 c.close();assert not err,err;return r

with sync_playwright() as p:
 b=launch(p)
 first=visit(b)
 assert first['mid']!='none' and first['now'] and first['seen']=='1',('أول زيارة تعرض المقدمة',first)
 back=visit(b,ls={'majrah-intro-seen':'1'})
 assert back['mid']=='none' and not back['now'],('الزيارة التالية بلا صاروخ',back)
 same=visit(b,ss={'majrah-launch':'1'})
 assert same['mid']=='none' and not same['now'],('نفس الجلسة',same)
 calm=visit(b,motion='reduce')
 assert calm['mid']=='none' and not calm['now'],('تقليل الحركة',calm)
 share=visit(b,hash='#p/x')
 assert share['mid']=='none',('رابط المشاركة',share)
 print('intro once ok')
