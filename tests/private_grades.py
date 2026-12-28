"""خصوصية الدرجات: الطالب يصله تفصيله هو ومجاميع غيره فقط، والنتائج لا تتغيّر. بيانات وهمية، ولا يختبر صلاحيات الخادم."""
import re,random
from real import *
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/'term.html').read_text(encoding='utf-8');fake=(ROOT/'tests/fake_firebase.js').read_text(encoding='utf-8')
own=re.search(r"const OWNER='(\w+)'",src).group(1);R=random.Random(7)
ids=['s%d'%i for i in range(18)]
D={'term/groups':{'list':[{'id':'g%d'%i,'n':'مركبة %d'%i,'c':'#5FB9B2','sups':['sup1'] if i==1 else []} for i in range(1,7)]},
 'term/students':{'list':[{'id':s,'g':'g%d'%(i%6+1),'n':'طالب %d'%i} for i,s in enumerate(ids)]},
 'term/duels':{'list':[{'id':'d1','a':'g1','b':'g2','w':2,'r':7}]},'admins/sup1':{'role':'sup','n':'مشرف'}}
D['term/students']['list'][3]['h']=[{'g':'g1','to':2}];D['term/students']['list'][17]['x']=1
for w in range(1,6):
 g=D['term/w%d'%w]={};b=D['term/bo%d'%w]={}
 for s in ids:
  if R.random()<.12:continue
  g[s]={'trip':R.choice([0,40,65,105]),'hal':R.choice([0,3,7.5,10])}
  if R.random()<.5:g[s]['hd']=R.randint(0,4)
  if R.random()<.3:g[s]['_mx']=R.randint(50,150)
  if R.random()<.3:g[s]['_msn']={'p':3}
  if R.random()<.3:g[s]['_msg']='a'
  if R.random()<.4:b[s]={'n%d'%k:{'id':'n%d'%k,'s':s,'w':w,'k':'gen','v':R.choice([-3,2,5]),'note':'سرّ-'+s+'-','by':'المشرف','at':k+1,**({'void':1} if k else {})} for k in range(2)}
D['term/w1']['s0']={'trip':65,'hal':7.5,'_msn':{'p':3}};D['term/bo1']['s0']={'q':{'id':'q','s':'s0','w':1,'k':'gen','v':-3,'note':'سرّ-s0-','by':'المشرف','at':1}}
for w in (3,5):D['term/w%d'%w].pop('s0',None);D['term/bo%d'%w].pop('s0',None) # آخر أسبوع لا رصد فيه لصاحب الجلسة
RES="flat([ranked().map(x=>[x.id,x.win,x.pct,x.pts,x.fuel]),studentsRanked().map(x=>[x.s.id,x.t,x.rk,streakOf(x.s.id)]),DUELS().map(d=>duelState(d)),lastW(),released().map(w=>weekHas(w)),[1,2].map(seasonChamps),badges('s0').map(b=>b[3])])"
with sync_playwright() as p:
 b=launch(p)
 def ctx(user,rules,db,sess=None,staff=False):
  c=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce');t=c.new_page();t.on('pageerror',lambda e:errors.append(str(e)))
  t.route('**/*',lambda r:r.fulfill(content_type='text/html',body=src) if r.request.is_navigation_request() else r.fulfill(content_type='application/javascript',body=fake if 'firebase-app-compat' in r.request.url else ''))
  t.add_init_script("""(([u,r,d,s,st])=>{if(localStorage.getItem('fake-db'))return;const S=(k,v)=>localStorage.setItem(k,v);S('fake-lat','40');S('fake-rules',r);S('fake-user',JSON.stringify(u));S('fake-db',JSON.stringify(d));if(st)S('fake-staff',u.uid);if(s)S('majrah-term-sess',JSON.stringify(s))})(%s)"""%json.dumps([user,rules,db,sess,staff]))
  t.goto('http://site.test/term.html#'+('admin' if staff else 'me'),wait_until='commit');t.wait_for_function("typeof S!=='undefined'&&S.ready&&S.raw.students&&(S.fresh||!S.staff)",timeout=20000);t.wait_for_timeout(500);return t
 DBof=lambda t:json.loads(t.evaluate("localStorage.getItem('fake-db')"))
 def student(sid,db,rules='new'):
  i=int(sid[1:]);db=json.loads(json.dumps(db));db['term_sess/u']={'g':'g%d'%(i%6+1),'k':'k','sid':sid};db['term_claim/'+sid]={'uid':'u','g':'g%d'%(i%6+1),'at':1}
  return ctx({'uid':'u','isAnonymous':True},rules,db,{'g':'g%d'%(i%6+1),'sid':sid})
 import datetime;start=(datetime.date.today()-datetime.timedelta(days=30)).isoformat()
 for up in (0,3):
  D['term/meta']={'name':'ت','start':start,'weeks':8,'rkMax':900,'upTo':up,'hide':False,'boMoved':1,'msn':[{'w':1,'t':'مهمة','p':3}]}
  s=student('s0',D);old=s.evaluate(RES);s.context.close()
  # القواعد القديمة: لا يُفعَّل شيء، والحفظ يعمل كما كان
  a=ctx({'uid':own},'old',D,staff=True);a.evaluate("()=>pubSync()");a.wait_for_timeout(300)
  d=DBof(a);assert 'pvt' not in d['term/meta'] and not [k for k in d if re.match(r'term/p[ws]|term_my',k)],'لا تفعيل قبل القواعد'
  a.evaluate("Store.merge('w1',{s1:{trip:40}})");assert DBof(a)['term/w1']['s1']['trip']==40;a.context.close()
  # القواعد الجديدة: ينقل ثم يطابق ثم يفعّل
  a=ctx({'uid':own},'new',D,staff=True);full=a.evaluate(RES)
  a.wait_for_function("S.raw.meta.pvt===1",timeout=30000);d=DBof(a);assert a.evaluate(RES)==full
  assert all(d[k]==D[k] for k in D if re.match(r'term/(w|bo)\d',k)),'المصدر لا يتغيّر'
  assert not any('s17' in d['term/pw%d'%w] for w in range(1,6)) and 'سرّ' not in json.dumps([d['term/pw%d'%w] for w in range(1,6)],ensure_ascii=False)
  assert all(set(r)<=set('ipbhr') for w in range(1,6) for r in d['term/pw%d'%w].values())
  a.evaluate("()=>{__fblog.length=0;return pubSync()}");assert a.evaluate("__fblog.length")==0,'لا كتابة بلا تغيير'
  # الطالب: النتائج نفسها، ولا تفصيل لغيره
  s=student('s0',d);assert s.evaluate(RES)==old,(up,s.evaluate(RES),old)
  subs=s.evaluate("__fblog.filter(x=>x[0]==='sub').map(x=>x[1])");n=up or 8
  assert not [x for x in subs if re.fullmatch(r'term/((w|bo|ps)\d+|bonus|log)',x)],subs
  assert sorted(x for x in subs if x.startswith('term_my'))==['term_my/s0/w/w%d'%w for w in range(1,n+1)]
  raw=s.evaluate("JSON.stringify(S.raw)");assert 'سرّ-s0-' in raw and not re.search(r'سرّ-s(?!0-)',raw)
  assert s.evaluate("Object.keys(S.raw).filter(k=>/^(w|bo)\\d+$/.test(k)).every(k=>Object.keys(S.raw[k]).join()==='s0')")
  assert s.evaluate("wScore(1,'s0').trip")==65 and s.locator('.journey.published').count()==1
  s.evaluate("()=>{$('#jLog').open=true;$('[data-jweek=\"1\"]').click()}");assert 'سرّ-s0-' in s.text_content('#jWeek'),'تفاصيل الطالب باقية له'
  if up:assert 'pw4' not in raw and s.evaluate("sWeek(4,'s0')")==0
  for w in (390,1440):
   s.set_viewport_size(dict(width=w,height=900))
   for h in ('galaxy','groups','group/g1','board','wall','log','me'):
    s.evaluate("h=>{location.hash=h}",h);s.wait_for_timeout(120);assert s.evaluate("document.documentElement.scrollWidth<=innerWidth"),(w,h)
  # الإخفاء يزيل التفاصيل، والرجوع اليدوي يعيد الطريقة السابقة
  s.evaluate("firebase.firestore().doc('term/meta').set({hide:true},{merge:true})");s.wait_for_timeout(300);assert not s.evaluate("Object.keys(S.raw).filter(k=>/^(w|bo|pw)\\d+$/.test(k)).length")
  s.evaluate("firebase.firestore().doc('term/meta').set({hide:false,pvt:-1},{merge:true})");s.wait_for_timeout(300);assert s.evaluate(RES)==old,'الرجوع'
  s.context.close()
  # بلا اسم مختار: المجاميع فقط
  x=json.loads(json.dumps(d));x['term_sess/u']={'g':'g1','k':'k'};s=ctx({'uid':'u','isAnonymous':True},'new',x,{'g':'g1'})
  assert not s.evaluate("__fblog.some(x=>x[1].startsWith('term_my'))") and s.evaluate("studentsRanked()[0].t")>0;s.context.close()
  # كل حفظ من المشرف يصل كاملًا في دفعة واحدة
  m=ctx({'uid':'sup1'},'new',d,staff=True);assert m.evaluate("!isAdmin()&&myGroups().join()")=='g1'
  m.evaluate("()=>{pubOff=Infinity;__fblog.length=0;return Store.merge('w1',{s0:{trip:40,hal:null,_msg:'b'}})}")
  assert sorted(m.evaluate("__fblog.map(x=>x[1])")[0])==['term/ps1','term/pw1','term/w1','term_my/s0/w/w1']
  m.evaluate("()=>bonSave({id:'new',s:'s0',w:1,k:'gen',v:5,note:'جديد',at:9})");e=DBof(m)
  assert e['term_my/s0/w/w1']['w']=={'trip':40,'_msn':{'p':3},'_msg':'b'} and set(e['term_my/s0/w/w1']['bo'])=={'q','new'} and e['term/pw1']['s0']['i']==40 and e['term/pw1']['s0']['b']==5
  assert m.evaluate("Object.keys(pubDiff(1,ST().map(s=>s.id))).length")==0
  # مسح كل ما للطالب يمسح النسختين
  m.evaluate("()=>Store.merge('w1',{s0:null})");m.evaluate("()=>Store.merge('bo1',{s0:null})");e=DBof(m);assert 's0' not in e['term/pw1'] and 's0' not in e['term/ps1'] and 'term_my/s0/w/w1' not in e
  # صفحة قديمة حفظت المصدر وحده: يصلحها المشرف لطلابه فقط
  m.evaluate("async()=>{const f=firebase.firestore();await f.doc('term/w1').set({s0:{trip:65},s1:{trip:0}},{merge:true});pubOff=0;pubBusy=false;await pubSync()}");e=DBof(m)
  assert e['term/pw1']['s0']['i']==65 and e['term/pw1'].get('s1')==d['term/pw1'].get('s1');m.context.close()
  # تغيير البنود يحدّث المجاميع
  a.evaluate("()=>Store.merge('meta',{msn:[{w:1,t:'مهمة',p:9}]})");a.evaluate("async()=>{while(pubBusy)await new Promise(r=>setTimeout(r,50));await pubSync()}");assert a.evaluate("ST().every(s=>[1,2,3,4,5].every(w=>!Object.keys(pubDiff(w,[s.id])).length))")
  a.context.close()
 assert not errors,errors
 b.close();print('private grades ok')
