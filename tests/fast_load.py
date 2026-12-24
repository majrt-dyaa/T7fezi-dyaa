"""قياس زمن الظهور على Firebase بديل بتأخير ٤٠٠ms لكل طلب. لا يتصل بالشبكة.
مع تقليل الحركة، لأن الانطلاقة تظهر مع كل دخول وتغطي لحظة ظهور البيانات."""
from real import launch,sync_playwright,Path
import json,time
ROOT=Path(__file__).resolve().parents[1]
DOC=(ROOT/'term.html').read_text();FAKE=(ROOT/'tests/fake_firebase.js').read_text()
names=['سالم','محمد','عبدالله','يحيى','سعد','فيصل','ماجد','حسين','بدر','علي','عمر','راشد']
students=[{'id':'s%d'%i,'g':'g%d'%(i%3+1),'n':n} for i,n in enumerate(names)]
term={'meta':{'name':'الترم الثاني','start':time.strftime('%Y-%m-%d',time.localtime(time.time()-22*86400)),'weeks':16,'upTo':0,'rkMax':1200},
 'groups':{'list':[{'id':'g%d'%i,'n':'مكوك %d'%i,'c':'#5FB9B2'} for i in (1,2,3)]},'students':{'list':students},'bonus':{'list':[]}}
for w in (1,2,3):term['w%d'%w]={s['id']:{'trip':20+i} for i,s in enumerate(students)}
SERVER={'term/'+k:v for k,v in term.items()};SERVER['term_secret/g1']={'k':'x'}
INIT="""(([sc,S])=>{if(sessionStorage.i)return;sessionStorage.i=1;localStorage.clear();localStorage.setItem('fake-lat','400');localStorage.setItem('majrah-gfx-q','0')
 const db=JSON.parse(JSON.stringify(S));localStorage.setItem('fake-user',JSON.stringify({uid:'dev1',isAnonymous:true}))
 if(sc==='visitor'){localStorage.setItem('fake-cache',JSON.stringify({'term/meta':db['term/meta'],'term/groups':db['term/groups']}));localStorage.setItem('majrah-pub-snap',JSON.stringify({meta:db['term/meta'],groups:db['term/groups']}))}
 else{localStorage.setItem('fake-cache',JSON.stringify(Object.fromEntries(Object.entries(db).filter(([k])=>k.startsWith('term/')))));localStorage.setItem('majrah-term-sess',JSON.stringify({g:'g1',sid:'s0'}))
  db['term_sess/dev1']=sc==='migrate'?{g:'g1',k:'x',at:1}:{g:'g1',k:'x',at:1,sid:'s0'};if(sc==='student')db['term_claim/s0']={uid:'dev1',g:'g1',at:1}}
 localStorage.setItem('fake-db',JSON.stringify(db))})(%s)"""
def run(b,sc):
 c=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce')
 def route(r):
  u=r.request.url
  if r.request.is_navigation_request():return r.fulfill(content_type='text/html',body=DOC)
  if 'firebase-app-compat' in u:return r.fulfill(content_type='application/javascript',body=FAKE)
  return r.fulfill(content_type='application/javascript',body='')
 c.route('**/*',route);c.add_init_script(INIT%json.dumps([sc,SERVER]))
 t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)))
 want='.docks button' if sc=='visitor' else '.journey'
 t0=time.time();t.goto('http://localhost/term.html'+('' if sc=='visitor' else '#me'),wait_until='commit')
 shown=None
 while time.time()-t0<8:
  if t.evaluate("w=>!!document.querySelector('#view '+w)&&!document.querySelector('#splash:not(.off)')",want):shown=int((time.time()-t0)*1000);break
  t.wait_for_timeout(20)
 t.wait_for_timeout(2600)
 end=t.evaluate("({gate:!!document.querySelector('.join'),journey:!!document.querySelector('.journey'),claim:!!JSON.parse(localStorage.getItem('fake-db'))['term_claim/s0']})")
 c.close();assert not err,err;return shown,end
with sync_playwright() as p:
 b=launch(p)
 v,_=run(b,'visitor');assert v is not None and v<500,('visitor',v)
 s,e=run(b,'student');assert s is not None and s<600 and e['journey'],('student',s,e)
 m,e=run(b,'migrate');assert m is not None and m<600 and e['journey'] and e['claim'] and not e['gate'],('migrate',m,e)
 r,e=run(b,'revoked');assert e['gate'] and not e['journey'],('revoked',e)
 print('fast load ok: visitor %dms, student %dms, migrate %dms, revoked→gate'%(v,s,m))
