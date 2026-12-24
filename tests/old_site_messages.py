"""الموقع القديم: ما يكتبه الزائر لا يُنفَّذ في لوحة الإدارة، والطالب تصله رسائله بعد ربط جهازه."""
import pathlib,sys
from playwright.sync_api import sync_playwright
SITE=(pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).parents[1])/'index.html'
OWNER='Ycq9SBu9zMND4sfXEfaEPEGT64q2'
BAD='<img src=x onerror="window.hit=(window.hit||0)+1">'
STUB=r"""(()=>{const {db:DB,user,lag}=window.__cfg,subs=[];let me=user;const col=p=>p.split('/')[0]
 const owner=me&&me.uid==='%s',deny=()=>Object.assign(Error('denied'),{code:'permission-denied'})
 // تقليد لقراءة inbox وrec فقط: للمدير أو لصاحب التسجيل
 const can=p=>!['inbox','rec'].includes(col(p))||owner||(me&&DB['visitors/'+p.split('/')[1]]?.uid===me.uid)
 const snap=p=>({exists:!!DB[p],id:p.split('/').pop(),data:()=>DB[p]&&JSON.parse(JSON.stringify(DB[p])),metadata:{fromCache:false}})
 const fire=()=>subs.slice().forEach(f=>f())
 const doc=p=>({id:p.split('/').pop(),async get(){if(!can(p))throw deny();return snap(p)},async set(v,o){(window.__w=window.__w||[]).push([p,v]);DB[p]=o&&o.merge?{...DB[p],...v}:v;setTimeout(fire)},async delete(){delete DB[p];setTimeout(fire)},
  onSnapshot(a,b){const er=typeof b==='function'?b:()=>{};let on=true;const f=()=>{if(!on)return;if(!can(p)){on=false;window.__den=(window.__den||0)+1;er(deny());return}a(snap(p))};setTimeout(()=>{subs.push(f);f()},20);return()=>{on=false}}})
 const all=c=>Object.keys(DB).filter(k=>col(k)===c).map(k=>snap(k))
 const coll=c=>({doc:i=>doc(c+'/'+i),async add(){},async get(){return{docs:all(c)}},where(){return this},orderBy(){return this},limit(){return this},onSnapshot(a){const f=()=>a({docs:all(c),docChanges:()=>[]});setTimeout(()=>{subs.push(f);f()},20);return()=>{}}})
 const fs={enablePersistence:()=>Promise.resolve(),doc,collection:coll},F=()=>fs;F.FieldValue={delete:()=>undefined}
 const ls=[];const au={get currentUser(){return me},onAuthStateChanged(f){ls.push(f);setTimeout(()=>f(me),20);return()=>ls.splice(ls.indexOf(f),1)},
  async signInAnonymously(){await new Promise(r=>setTimeout(r,lag||50));me={uid:'anon1',isAnonymous:true};ls.slice().forEach(f=>f(me))},isSignInWithEmailLink:()=>false,async signOut(){}}
 window.firebase={initializeApp(){},firestore:F,auth:()=>au}})()"""%OWNER
def page(b,db,user=None,visitor=None,lag=50):
 import json
 t=b.new_context(viewport=dict(width=390,height=844),reduced_motion='reduce').new_page();t.errors=[]
 t.on('pageerror',lambda e:t.errors.append(str(e)))
 html=SITE.read_text(encoding='utf-8')
 t.route('**/*',lambda r:r.fulfill(content_type='text/html',body=html) if r.request.is_navigation_request() else r.abort())
 t.add_init_script('window.__cfg=%s;%s;%s'%(json.dumps(dict(db=db,user=user,lag=lag)),"localStorage.setItem('diya-visitor',%s)"%json.dumps(json.dumps(visitor)) if visitor else '',STUB))
 t.goto('http://localhost/index.html');return t
msg=lambda i,t:{'id':i,'t':t,'at':1700000000000}
with sync_playwright() as p:
 b=p.chromium.launch()
 db={'visitors/v1':{'n':'طالب تجريبي','t':1,'uid':'anon1'},'visitors/v2':{'n':'زائر','t':1,'uid':'x'},
  'inbox/v1':{'m':[msg('m1','رسالة أولى')]},'inbox/v2':{'m':[msg('m2','رسالة ثانية'),msg('m3','رسالة ثالثة')]},
  'rec/v1':{'s':{'m1':1},'r':{'m1':'❤️','t_m1':[{'t':'رد سليم'+BAD,'at':1}]}},
  'rec/v2':{'s':{'m2':1},'r':{'m2':BAD,'t_m2':'ليست قائمة','m3':[BAD]}},
  'state/fx':{'rates':[{'id':'r1','t':'تقييم','open':True}]},
  'fb/v2':{'n':BAD,'v':{},'r':{'r1':{'s':99,'c':BAD,'at':1}},'t':1}}
 t=page(b,db,{'uid':OWNER,'isAnonymous':False});t.wait_for_function('DB&&!ro',timeout=30000)
 # لوحة الرسائل
 t.evaluate("()=>{view={t:'adm',tab:'msg'};drawV()}");t.wait_for_function("MSGS&&Object.keys(RECS).length===2&&VIS");t.wait_for_timeout(300)
 out=t.evaluate("aMsg()");t.wait_for_timeout(500)
 assert not t.evaluate('window.hit'),'نُفّذ كود كتبه زائر في لوحة الرسائل'
 assert '<img src=x' not in out and '· ❤️' in out and 'رد سليم' in out and 'رسالة ثالثة' in out
 # نجوم التقييم بقيمة خارج المدى لا تعطل اللوحة
 assert t.evaluate("[99,-3,'x',null,2.6].map(n=>{const d=document.createElement('div');d.innerHTML=stars(n);return d.textContent.length})")==[5]*5
 assert t.evaluate("stars(4).startsWith('<span class=\"stx \">★★★★<s>★</s>')")
 assert not t.errors,t.errors
 # الطالب: التسجيل غير مربوط بعد، فتُرفض القراءة أولًا ثم تصل الرسالة بعد الربط
 db['visitors/v1']={'n':'طالب تجريبي','t':1}
 t=page(b,db,None,{'id':'v1','n':'طالب تجريبي','ok':True},lag=1500)
 t.wait_for_function("INB.length===1&&REC.r.m1==='❤️'",timeout=25000)
 assert t.evaluate("__den>=1&&__cfg.db['visitors/v1'].uid==='anon1'")
 # الرد يُكتب في مستند صاحبه فقط
 t.evaluate("async()=>{__w=[];await recSave()}");assert t.evaluate("__w.map(x=>x[0])")==['rec/v1']
 # جهاز آخر يحمل معرّف غيره لا تصله الرسائل
 db['visitors/v1']['uid']='other'
 t2=page(b,db,None,{'id':'v1','n':'غيره','ok':True});t2.wait_for_timeout(6000);assert t2.evaluate("INB.length")==0
 assert not t.errors and not t2.errors,(t.errors,t2.errors)
 b.close();print('old site messages ok')
