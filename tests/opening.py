"""باقة التدشين: ملف التثبيت وبطاقة المشاركة، ومشهد التدشين على شاشة الحلقة."""
from real import *
import re,struct
ROOT=Path(__file__).resolve().parents[1];DOC=(ROOT/'term.html').read_text(encoding='utf-8')
size=lambda f:struct.unpack('>II',(ROOT/f).read_bytes()[16:24])
# التثبيت يفتح موقع الترم لا الموقع القديم
assert '<link rel="manifest" href="term.webmanifest">' in DOC
m=json.loads((ROOT/'term.webmanifest').read_text(encoding='utf-8'))
assert m['start_url']==m['scope']==m['id']=='term.html' and m['dir']=='rtl'
for i in m['icons']:assert '%dx%d'%size(i['src'])==i['sizes'],i
assert any(i.get('purpose')=='maskable' for i in m['icons']) and size('term-apple-icon.png')==(180,180)
assert json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))['start_url']=='./','الموقع القديم كما هو'
og=dict(re.findall(r'<meta property="og:([\w:]+)" content="([^"]+)">',DOC))
assert og['image'].startswith('https://') and (ROOT/og['image'].rsplit('/',1)[1]).stat().st_size<300_000 and og['title'] and og['description']
FIT="""()=>{const bad=[],W=innerWidth,H=innerHeight,see=e=>{for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x);if(c.visibility==='hidden'||+c.opacity===0)return false}return true},box=e=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()}
 const L=$$('#slide :is(h2,.k,.sub,b)').filter(see).map(e=>[e.textContent,box(e)])
 for(const [t,q] of L)if(q.left<0||q.right>W||q.top<0||q.bottom>H)bad.push('خارج '+t)
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i][1],b=L[j][1];if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>2&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>6)bad.push(L[i][0]+' × '+L[j][0])}
 return bad}"""
with sync_playwright() as p:
 b=launch(p);t=setup(b,staff=True);E=t.evaluate
 E("()=>{document.documentElement.requestFullscreen=undefined;window.saved=JSON.stringify(S.raw);go('admin');admTab='show';RENDER()}")
 t.wait_for_selector('#opGo');E("$('#opGo').click()");assert E("SL.length===2&&!castAuto&&$('#show').matches('.on.first')") and 'بسم الله' in E("$('#slide').innerText")
 E("endShow()")
 # كل المقاسات، وبعدد مكوكات أكبر
 for n in (6,12):
  E("n=>{const L=G().map(g=>({...g}));while(L.length<n)L.push({...L[L.length-6],id:'x'+L.length});S.raw.groups={list:L};MCACHE.v=null;MEMO={}}",n);assert E("G().length")==n
  for w,h in ((1920,1080),(1280,720),(1024,768))+(((390,844),) if n==6 else ()):
   t.set_viewport_size(dict(width=w,height=h));E("startOpening();nextSlide()");t.wait_for_timeout(450);x=E(FIT);assert not x,(n,w,'قبل',x)
   assert E("$$('.lpShips svg').length")==n and E("$$('.lpShips svg').every(v=>{const r=v.getBoundingClientRect();return r.top>0&&r.bottom<=innerHeight})")
   E("nextSlide()");t.wait_for_timeout(450);x=E(FIT);assert not x,(n,w,'بعد',x);assert E("$('.lpad').matches('.up')&&!castEnd&&si===1"),'تقليل الحركة: النهاية مباشرة'
   txt=E("$('#slide').innerText");assert 'انطلقت الرحلة' in txt and 'نقطة' not in txt and 'المركز' not in txt
   E("endShow()")
 E("()=>{S.raw=JSON.parse(saved);MCACHE.v=null;MEMO={}}")
 # بالحركة: ضغطة تبدأ، وضغطة أثناءها تكمل، والأخيرة تفتح الخريطة
 t.set_viewport_size(dict(width=1280,height=720));t.emulate_media(reduced_motion='no-preference')
 E("startOpening();nextSlide()");t.wait_for_timeout(300);E("nextSlide()");assert E("$('.lpCount').textContent==='٣'&&!$('.lpad').matches('.up')")
 t.wait_for_function("$('.lpad.ign')");assert E("$('.lpCount').textContent")=='انطلاق!'
 t.wait_for_function("$('.lpad.up')&&!castEnd");assert E("si")==1
 E("nextSlide()");assert E("document.body.classList.contains('big')&&!$('#show').classList.contains('on')&&route().p==='galaxy'")
 E("$('[data-act=big]').click()")
 E("startOpening();nextSlide();nextSlide()");t.wait_for_timeout(200);E("nextSlide()");assert E("$('.lpad').matches('.up')&&si===1"),'ضغطة أثناء العد تكمله'
 # الخروج يلغي كل شيء، ولا يعلق أثره بالعرض التقديمي
 E("startOpening();nextSlide();nextSlide()");t.keyboard.press('Escape');t.wait_for_timeout(200);assert E("!castEnd&&!castNext&&!$('#slide').innerHTML&&!document.body.classList.contains('big')")
 E("showOpt={from:4,to:4,order:'asc',per:'skip'};startShow();si=SL.length-1;drawSlide();castEnd=null;nextSlide()");assert not E("document.body.classList.contains('big')||$('#show').classList.contains('on')")
 assert E("JSON.stringify(S.raw)===saved"),'لا يكتب بيانات'
 # الطالب لا يصل إليه
 t.close();t=setup(b);t.evaluate("go('admin')");t.wait_for_timeout(300);assert not t.evaluate("!!$('#opGo')")
 assert not errors,errors
 print('opening ok')
