"""تحصين الموقع: القيم المخزّنة لا تُنفَّذ، والمخفي لا يُعرض، والملغى لا يبقى. بيانات وهمية، ولا يختبر صلاحيات الخادم."""
import re
from real import *
BAD='"><img src=x onerror="window.hit=1">'
now='Date.now()'
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 db=lambda:json.loads(E("localStorage.getItem('majrah-term-demo-v3')"))
 def load(change,staff=None):
  E("([f,s])=>{const k='majrah-term-demo-v3',d=JSON.parse(localStorage.getItem(k));(new Function('d',f))(d);localStorage.setItem(k,JSON.stringify(d));s?sessionStorage.setItem(k+'-staff',JSON.stringify(s)):sessionStorage.removeItem(k+'-staff')}",[change,staff])
  t.reload();t.wait_for_function("S.ready&&S.raw.meta");E("()=>{$('.sp-skip')?.click()}");t.wait_for_timeout(300)
 go=lambda h:(E("h=>{location.hash=h}",h),t.wait_for_timeout(300))
 admin={'n':'مدير','role':'owner','uid':'demo'}
 # قيم مخزّنة فيها وسوم: الفائدة المؤرشفة والدرجة والبونص
 load("""const B=%s,at=Date.now();d.term.wall={list:[{id:'l1',t:'درس',cat:'عام',at},{id:'l2',t:'سبورة سرية',cat:'عام',at,hide:1},{id:'l3',t:'لقاء',tr:'x9',at}]};
  d.term.bw1={k1:{id:B,l:'l1',s:'s0',g:'g1',n:'سالم',txt:'فائدة مؤرشفة',at:at-1e6}};d.term.w1.s0={trip:B};d.term.bo1={s0:{z1:{id:'z1',s:'s0',k:'gen',v:2,w:B,at:1,by:'أ'}}}"""%json.dumps(BAD),admin)
 assert E("S.ben.find(b=>b.txt==='فائدة مؤرشفة').id")=='k1','مفتاح المستند يغلب الحقل المخزّن'
 for h in ('lesson/l1','wall','admin/scores','admin/bonus'):
  go(h)
  if h=='admin/scores':E("()=>{scG='g1';scW=1;RENDER()}")
  t.wait_for_timeout(150);assert not E("window.hit") and t.locator('#view img[src=x]').count()==0,h
 # الاعتماد والإخفاء يعملان على الأرشيف
 go('lesson/l1');t.click('[data-bhide="k1"]');t.wait_for_timeout(200);x=db()['term']['bw1'];assert x['k1']['hide']==1 and x['_k']=='k1' and x['k1']['txt']=='فائدة مؤرشفة'
 # السبورة المخفية تُفتح للإدارة فقط
 go('lesson/l2');assert 'سبورة سرية' in t.inner_text('#view')
 load("d.term.w1.s0={trip:105};d.term.bo1={}");go('lesson/l2');assert 'سبورة سرية' not in t.inner_text('#view') and t.locator('#benT').count()==0
 # الدرجة الممكنة المخزّنة لا تخرج عن المدى
 w=E("weekMax()");load("d.term.w1.s0={trip:20,_mx:1e9};d.term.w2.s0={trip:20,_mx:.0001}")
 assert E("[possible(1,'s0'),possible(2,'s0')]")==[w,20]
 load("delete d.term.w1.s0._mx;delete d.term.w2.s0._mx")
 # حجرات المركبة: مزايدة تتجاوز السعة لا تفوز
 got=E("""()=>{const g=gStats,f=baseFuel,a=auctionState,A={id:'a',type:'moon'};const run=n=>{const ex={};gStats=()=>({moons:Array(n),cap:2});baseFuel=()=>1e4;auctionState=()=>({valid:[{g:'g1',amt:9},{g:'g1',amt:5}]});
  return[0,1,2].map(()=>resolveWinner(A,ex)?.amt||0)};const o=[run(1),run(2)];gStats=g;baseFuel=f;auctionState=a;return o}""");assert got==[[9,0,0],[0,0,0]],got
 # العرض: لا يعرض أسبوعًا غير معتمد
 load("d.term.meta.upTo=2;d.term.meta.hide=false",admin)
 assert E("()=>{showOpt={from:3,to:4,order:'asc',per:'mem'};SL=[];startShow();return SL.length}")==0
 assert E("()=>{showOpt={from:1,to:4,order:'asc',per:'mem'};SL=[];startShow();const s=JSON.stringify(SL);endShow();return SL.length>0&&s.includes(fmt(sTotal('s0',[1,2])))}")
 # الشاشة العامة لا تكشف النتائج أثناء الإخفاء حتى لو فتحها مدير
 load("d.term.meta.hide=true",admin);assert E("()=>{castLoop();return [castSee,JSON.stringify(SL).includes('تنتظر الإعلان')]}")==[False,True]
 # الإنقاذ لا يُثبَّت أثناء الإخفاء
 E("()=>{window.W=[];const f=Store.merge;Store.merge=(i,v)=>{W.push([i,v]);return f(i,v)};rescueFreeze()}");assert E("W.length")==0
 # تجديد الرابط أثناء الإخفاء ينقل التقرير المنشور كما هو
 load("d.term.groups={list:[{id:'g1',n:'مركبة أ'}]};d.ptok={s0:'T'.repeat(24),gone:'G'.repeat(24)};d.parent={['T'.repeat(24)]:{v:1,n:'سالم',tot:7},['G'.repeat(24)]:{v:1}};d.secret={g1:'1',old:'2'}",admin)
 t.wait_for_function("S.ptok&&S.codes");E("()=>dropStale()");t.wait_for_timeout(200);d=db();assert 'gone' not in d['ptok'] and list(d['parent'])==['T'*24] and list(d['secret'])==['g1'],(d['ptok'],d['secret'])
 E("revokeParent('s0')");t.wait_for_timeout(200);d=db();assert len(d['parent'])==1 and list(d['parent'].values())[0]['tot']==7 and 'T'*24 not in d['parent']
 # الصلاحيات: مشرف بلا اعتماد لا يدخل، ولائحة السبورات والمزادات مطابقة
 load("d.term.meta.hide=false;d.term.groups={list:[{id:'g1',n:'مركبة أ',sups:['demo-sup','fired']}]};d.scope={'term_scope/fired':{s:['s0']}};d.term.auctions={list:[{id:'a1',st:'open',ends:9e12,type:'moon'},{id:'a2',st:'done',ends:5}]};d.term.students.list[0].tr='x9'",admin)
 t.wait_for_function("S.scope");E("()=>{okAt=0;scBusy=false;return syncScope()}")
 for _ in range(20):
  s=db()['scope']
  if 'term_scope/demo-sup' in s and 'term_scope/fired' not in s:break
  t.wait_for_timeout(100);E("syncScope()")
 assert 'term_scope/demo-sup' in s and 'term_scope/fired' not in s,s.keys()
 assert s['term_gm/_gate']=={'s':[],'w':{'l3':'x9'},'h':['l2'],'a':{'a1':9e12}} and s['term_gm/g1']['t']=={'s0':'x9'},s
 assert E("()=>{window.n=0;const f=Store.setScope;Store.setScope=(k,v)=>{n++;return f(k,v)};return syncScope().then(()=>n)}")==0,'لا كتابة بلا تغيير'
 assert E("()=>{S.fresh=false;S.scope={};return syncScope().then(()=>n)}")==0,'نسخة محفوظة قديمة لا تعيد صلاحية'
 # داخل إطار موقع آخر لا تعمل الصفحة
 for f in ('term.html','index.html'):
  q=b.new_page();doc=(ROOT/f).read_text(encoding='utf-8')
  q.route('**/*',(lambda doc:lambda r:r.fulfill(content_type='text/html',body='<iframe src="http://site.test/x"></iframe>' if 'outer' in r.request.url else doc) if r.request.is_navigation_request() else r.abort())(doc))
  q.goto('http://outer.test/',wait_until='commit');q.wait_for_timeout(2500);assert q.frames[1].evaluate("document.documentElement.hidden"),f;q.close()
 assert not errors,errors
 # خانات الفوائد في العميل الحقيقي: رقم ثابت، والخانة المرفوضة تُتخطّى، والحد عشرة
 src=(ROOT/'term.html').read_text(encoding='utf-8');fn=re.search(r"async function slotAdd.*?code:'limit'\}\)\}",src,re.S).group(0)
 q=b.new_page();q.goto('about:blank')
 got=q.evaluate("""async src=>{const DB={'c/s_1_1':1},fs={collection:c=>({doc:i=>({set:async v=>{if(DB[c+'/'+i])throw{code:'permission-denied'};DB[c+'/'+i]=v}})})};const add=new Function('fs',src+';return slotAdd')(fs)
  await add('c','s_1',10,new Set(['s_1_0']),2);const all=new Set([...Array(10)].map((_,i)=>'s_1_'+i));let e;try{await add('c','s_1',10,all,3)}catch(x){e=x.code};return[Object.keys(DB),e]}""",fn)
 assert got==[['c/s_1_1','c/s_1_2'],'limit'],got
 # المدير ونسخة جهازه مطابقة للخادم: يعرف أنها حديثة، فتعمل مزامنة الصلاحيات
 q=b.new_page();fake=(ROOT/'tests/fake_firebase.js').read_text(encoding='utf-8');own=re.search(r"const OWNER='(\w+)'",src).group(1)
 q.route('**/*',lambda r:r.fulfill(content_type='text/html',body=src) if r.request.is_navigation_request() else r.fulfill(content_type='application/javascript',body=fake if 'firebase-app-compat' in r.request.url else ''))
 q.add_init_script("""(o=>{localStorage.clear();const D={'term/meta':{name:'ت',start:'2026-01-01',weeks:16,rkMax:100},'term/groups':{list:[{id:'g1',n:'أ',c:'#5FB9B2'}]},'term/students':{list:[{id:'s1',g:'g1',n:'س'}]}};
  localStorage.setItem('fake-lat','100');localStorage.setItem('fake-same','1');localStorage.setItem('fake-user',JSON.stringify({uid:o}));localStorage.setItem('fake-db',JSON.stringify(D))})(%s)"""%json.dumps(own))
 q.goto('http://site.test/term.html#admin',wait_until='commit');q.wait_for_function("typeof S!=='undefined'&&S.fresh&&S.bidsOk&&S.benLiveOk",timeout=15000)
 q.wait_for_function("(JSON.parse(localStorage.getItem('fake-db')))['term_gm/_gate']",timeout=25000)
 b.close();print('hardening ok')
