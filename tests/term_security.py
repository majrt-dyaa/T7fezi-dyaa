"""حماية الترم: البونص بالأسابيع ونقله، وطول الرمز، واسم صاحب الفائدة. بيانات وهمية، ولا يختبر صلاحيات الخادم."""
import re
from real import *
OLD=[{'id':'b1','s':'s0','k':'gen','v':5,'w':1,'note':'','at':1,'by':'أ'},{'id':'b2','s':'s1','k':'ded','v':-2,'w':2,'note':'ملاحظة','at':2,'by':'ب','void':1},
 {'id':'b3','s':'s0','k':'gen','v':3,'w':6,'note':'','at':3,'by':'أ'},{'s':'s2','k':'gen','v':1,'w':1,'at':4},{'id':'b5','s':'s2','k':'gen','v':4,'at':5}]
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 db=lambda:json.loads(E("localStorage.getItem('majrah-term-demo-v3')"))
 def load(change,staff=None):
  E("([f,s])=>{const k='majrah-term-demo-v3',d=JSON.parse(localStorage.getItem(k));(new Function('d',f))(d);localStorage.setItem(k,JSON.stringify(d));s?sessionStorage.setItem(k+'-staff',JSON.stringify(s)):sessionStorage.removeItem(k+'-staff')}",[change,staff])
  t.reload();t.wait_for_function("S.ready&&S.raw.meta");t.wait_for_timeout(300)
 totals=lambda:E("[JSON.stringify(ST().map(s=>[1,2,3,4,5,6].map(w=>sWeek(w,s.id)))),JSON.stringify(ranked().map(x=>[x.id,x.win]))]")
 admin={'n':'مدير','role':'owner','uid':'demo'};sup={'n':'مشرف','role':'sup','uid':'sup1'}
 # قبل النقل: القائمة القديمة تُقرأ كما هي
 load('d.term.bonus={list:%s}'%json.dumps(OLD),admin);E("()=>{tickAt=Date.now()+9e5}")
 E("()=>{bonBusy=true}");before=totals()
 if db()['term']['meta'].get('boMoved'):
  # عمل المدير الخلفي سبقنا بالنقل: قارن بحساب مباشر من القائمة القديمة
  before=E("()=>{const r=S.raw,x={};for(const k in r)if(/^bo\\d+$/.test(k)){x[k]=r[k];delete r[k]}MEMO={};const o=[JSON.stringify(ST().map(s=>[1,2,3,4,5,6].map(w=>sWeek(w,s.id)))),JSON.stringify(ranked().map(x=>[x.id,x.win]))];Object.assign(r,x);MEMO={};return o}")
 E("()=>{bonBusy=false;return moveBonus()}");t.wait_for_timeout(100);d=db()['term']
 assert d['meta']['boMoved']==1 and d['bonus']['list']==OLD,'القديم يبقى نسخة احتياطية'
 assert d['bo1']=={'s0':{'b1':OLD[0]}} and d['bo2']=={'s1':{'b2':OLD[1]}} and d['bo6']=={'s0':{'b3':OLD[2]}}
 assert totals()==before,'النقل لا يغيّر نقطة واحدة'
 assert E("BON().length")==5 and E("new Set(BON().map(b=>b.id)).size")==5
 # النقل المتكرر لا يكرر ولا يلغي تعديلًا أحدث
 E("Store.merge('bo1',{s0:{b1:{void:1}}})");E("Store.moveBonus()");d=db()['term'];assert d['bo1']['s0']['b1']['void']==1 and len(d['bo1']['s0'])==1
 E("Store.merge('bo1',{s0:{b1:{void:0}}})")
 # التسجيل والإلغاء والاسترجاع من الواجهة تمس طالبًا وأسبوعًا واحدًا
 E("()=>{window.W=[];for(const k of ['put','merge']){const f=Store[k];Store[k]=(i,v)=>{W.push([k,i,v]);return f(i,v)}}location.hash='admin/bonus'}");t.wait_for_selector('#bAdd')
 t.select_option('#bS','s3');t.select_option('#bW','2');t.fill('#bV','4');t.click('#bAdd');t.wait_for_timeout(200)
 w=E("W");assert len(w)==1 and w[0][:2]==['merge','bo2'] and list(w[0][2])==['s3'] and len(w[0][2]['s3'])==1,w
 i=list(w[0][2]['s3'])[0];assert db()['term']['bo2']['s1']['b2']==OLD[1]
 for v in (1,0):
  t.click(f'[data-bvoid="{i}"]');t.wait_for_timeout(200);assert db()['term']['bo2']['s3'][i]['void']==v and E("W.at(-1)")[1]=='bo2'
 assert E("bonusSum(2,'s3')")==4
 # الطالب: لا يحسب أسبوعًا غير معتمد
 load("d.term.meta.upTo=4");assert E("BON().filter(b=>+b.w>4).length")==0 and E("BON().length")>0
 assert E("[bonusSum(6,'s0'),bonusSum(1,'s0')]")==[0,5]
 # اسم صاحب الفائدة من قائمة الطلاب، لا من النص المرسل
 load("d.ben=[{id:'x1',l:'l1',s:'s0',g:'g1',n:'اسم منتحل',txt:'فائدة تجريبية',at:Date.now(),feat:1},{id:'x2',l:'l1',s:'',g:'g1',n:'كاتب قديم',txt:'فائدة قديمة',at:Date.now()}]")
 for r in ('wall','lesson/l1'):
  E("h=>{location.hash=h}",r);t.wait_for_timeout(300);x=t.inner_text('#view');assert 'اسم منتحل' not in x and 'سالم' in x,r
 assert 'كاتب قديم' in t.inner_text('#view')
 # الرمز: ٦ خانات للقديم و٨ للجديد، ويدخل بعد اكتمالها فقط
 E("()=>{localStorage.removeItem('majrah-term-sess')}")
 for code,flag in (('123456',1),('12345678',8)):
  t.goto('http://localhost/term.html?demo&guest=%s#join'%flag);t.wait_for_function("S.ready&&S.raw.meta")
  E("([c,f])=>{localStorage.removeItem('majrah-term-sess');const k='majrah-term-demo-v3',d=JSON.parse(localStorage.getItem(k));d.secret.g1=c;d.claims={};d.term.groups={list:DEF_GROUPS.map(g=>({...g,code:f}))};localStorage.setItem(k,JSON.stringify(d))}",[code,flag])
  t.reload();t.wait_for_function("S.ready&&S.raw.groups");E("()=>{$('.sp-skip')?.click();location.hash='join/g1'}");t.wait_for_selector('#pinx')
  n=len(code);assert t.locator('.pinSlots span').count()==n and E("+$('#pinx').maxLength")==n
  for w in (320,390,1440):
   t.set_viewport_size(dict(width=w,height=850));assert E("document.documentElement.scrollWidth<=innerWidth&&$$('.pinSlots span').every(x=>x.getBoundingClientRect().width>=20)"),(w,n)
  t.set_viewport_size(dict(width=320,height=850))
  t.type('#pinx',code[:-1]);assert t.is_disabled('#lgo') and t.is_visible('#pinx');assert E("$$('.pinSlots span').map(x=>x.textContent).join('')")==code[:-1]
  t.type('#pinx',code[-1]);t.wait_for_selector('[data-passenger]')
 # توليد الرموز: ٨ أرقام، ولا يتغيّر رمز قائم بلا تأكيد
 load("d.secret={g1:'123456',g2:'87654321'};d.term.groups={list:d.term.groups.list.map((g,i)=>({...g,code:i<1?1:i<2?8:0}))}",admin)
 E("()=>{window.ok=false;window.confirm=m=>{window.msg=m;return ok};location.hash='admin/groups'}");t.wait_for_selector('#rndAll');t.click('#rndAll');t.wait_for_timeout(200)
 assert E("msg") and db()['secret']=={'g1':'123456','g2':'87654321'}
 E("()=>{ok=true}");t.click('#rndAll');t.wait_for_timeout(500);d=db();assert d['secret']['g2']=='87654321' and len(d['secret'])==6 and all(re.fullmatch(r'[1-9]\d{7}',c) for c in d['secret'].values()),d['secret']
 assert all(g['code']==8 for g in d['term']['groups']['list'])
 assert not errors,errors
 # العميل الحقيقي: ما يشترك فيه الطالب، ومعاملة النقل
 src=(Path(__file__).resolve().parents[1]/'term.html').read_text(encoding='utf-8');store=src[src.index('function fbStore()'):src.index('function demoStore()')]
 q=b.new_page();q.goto('about:blank')
 sync=re.search(r"docSync=\(\)=>\{.*?one\(id,id==='students'\)\}",store,re.S).group(0)
 got=q.evaluate("""src=>{const run=meta=>{const docSubs={},S={raw:{meta}},one=id=>{docSubs[id]=()=>{}};let docSync;eval(src);docSync();return Object.keys(docSubs).filter(k=>/^(bonus|bo\\d+|w\\d+)$/.test(k)).sort()}
  return [{weeks:3,upTo:2},{weeks:3,upTo:2,boMoved:1},{weeks:3,upTo:2,boMoved:1,hide:true},{weeks:3,upTo:2,hide:true}].map(run)}""",sync)
 assert got==[['bo1','bo2','bonus','w1','w2'],['bo1','bo2','w1','w2'],[],[]],got
 mv=re.search(r"moveBonus:(\(\)=>fs\.runTransaction.*?merge:true\}\)\}\)),\n",store,re.S).group(1)
 helpers='\n'.join(re.search(x,src,re.S|re.M).group(0) for x in (r"^const BO=.*?$",r"^const bonMovable=.*?$",r"^function bonGap.*?$"))
 out=q.evaluate("""async([h,mv,list])=>{const DB={'term/bonus':{list},'term/bo1':{s0:{b1:{void:1}}}},ops=[];let wrote=false
  const fs={doc:k=>k,runTransaction:f=>f({get:async k=>{if(wrote)throw Error('read after write');return{exists:!!DB[k],data:()=>DB[k]}},set:(k,v,o)=>{wrote=true;ops.push([k,v,o])}})},clean=v=>JSON.parse(JSON.stringify(v))
  await (new Function('fs','clean',h+';return '+mv))(fs,clean)();return ops}""",[helpers,mv,OLD])
 assert [o[0] for o in out]==['term/bo2','term/bo6','term/meta'] and all(o[2]=={'merge':True} for o in out) and out[2][1]=={'boMoved':1},out
 b.close();print('term security ok')
