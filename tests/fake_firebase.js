// بديل Firebase للقياس فقط: ذاكرة محلية فورية (مثل enablePersistence) وخادم بتأخير ثابت.
(function(){
const L=+(localStorage.getItem('fake-lat')||400)
const DB=JSON.parse(localStorage.getItem('fake-db')||'{}')          // الخادم
const CACHE=JSON.parse(localStorage.getItem('fake-cache')||'{}')    // ذاكرة الجهاز
const saveCache=()=>localStorage.setItem('fake-cache',JSON.stringify(CACHE))
const saveDB=()=>localStorage.setItem('fake-db',JSON.stringify(DB))
const wait=ms=>new Promise(r=>setTimeout(r,ms))
const log=window.__fblog=[]
let user=JSON.parse(localStorage.getItem('fake-user')||'null')
const listeners=[]
const deny=()=>Object.assign(Error('denied'),{code:'permission-denied'})
const allowed=path=>{ // تقليد مختصر للقواعد: الحجز المفقود يُرفض للطالب
  if(path.startsWith('term_claim/'))return !!DB[path]&&DB[path].uid===user?.uid
  // fake-rules: تقليد قراءة الترم للطالب وكتابة المجموعة الجديدة. القواعد نفسها تُفحص في Firebase
  const rules=localStorage.getItem('fake-rules'),staff=localStorage.getItem('fake-staff')===user?.uid
  if(!rules||staff)return true
  const m=DB['term/meta']||{},open=n=>!m.hide&&(!m.upTo||+n<=m.upTo);let x
  if(x=/^term\/(w|bo|pw|ps)(\d+)$/.exec(path))return x[1]!=='ps'&&open(x[2])&&(x[1]==='pw'||m.pvt!==1)
  if(x=/^term_my\/([^/]+)\/w\/w(\d+)$/.exec(path))return rules==='new'&&open(x[2])&&DB['term_sess/'+user?.uid]?.sid===x[1]
  return true}
const writable=path=>!(path.startsWith('term_my/')&&localStorage.getItem('fake-rules')==='old')
const del={__del:1}
// set مع merge يدمج الخرائط بعمق مثل Firestore
const deep=(a,b)=>{const o={...a};for(const k in b){const v=b[k];if(v===undefined||v===del)delete o[k];else o[k]=v&&typeof v==='object'&&!Array.isArray(v)?deep(o[k]&&typeof o[k]==='object'?o[k]:{},v):v}return o}
function snap(path,fromCache){const d=(fromCache?CACHE:DB)[path];return{exists:!!d,id:path.split('/').pop(),data:()=>d?JSON.parse(JSON.stringify(d)):undefined,metadata:{fromCache}}}
function notify(path){for(const c of colls)if(path.startsWith(c.name+'/')&&path.split('/').length===2)c.next(path);for(const l of listeners)if(l.path===path)l.fire()}
function docRef(path){return{key:path,id:path.split('/').pop(),
  async get(o){log.push(['get',path,performance.now()|0]);await wait(L);if(!allowed(path))throw deny();CACHE[path]=DB[path];saveCache();return snap(path,false)},
  async set(d,o){log.push(['set',path,performance.now()|0]);await wait(L);if(!writable(path))throw deny();DB[path]=o&&o.merge?deep(DB[path]||{},d):d;saveDB();notify(path)},
  async update(d){await wait(L);DB[path]={...DB[path],...d};saveDB();notify(path)},
  async delete(){await wait(L);delete DB[path];saveDB();notify(path)},
  onSnapshot(a,b,c){const next=typeof a==='function'?a:b,err=typeof a==='function'?b:c;let live=true
    const l={path,fire:()=>{if(!live)return;if(!allowed(path)){err&&err(deny());return}CACHE[path]=DB[path];saveCache();next(snap(path,false))}}
    listeners.push(l);log.push(['sub',path,performance.now()|0])
    if(path in CACHE&&CACHE[path]!==undefined)setTimeout(()=>live&&next(snap(path,true)),15)
    setTimeout(()=>l.fire(),L)
    return()=>{live=false;listeners.splice(listeners.indexOf(l),1)}}}}
const colls=[]
function coll(name){const q={where:()=>q,orderBy:()=>q,limit:()=>q,
  onSnapshot(o,n){const next=typeof o==='function'?o:n,meta=o&&o.includeMetadataChanges;setTimeout(()=>{const docs=Object.keys(DB).filter(k=>k.startsWith(name+'/')).map(k=>({id:k.split('/')[1],data:()=>DB[k],exists:true}));const S=(f,ch)=>next({docs,docChanges:()=>ch?docs.map(doc=>({type:'added',doc})):[],metadata:{fromCache:f}})
    // نسخة الجهاز مطابقة للخادم: مثل Firebase الحقيقي، لا يصل خبر التحديث إلا لمن طلب تغيّر الحالة
    if(localStorage.getItem('fake-same')){S(true,1);if(meta)setTimeout(()=>S(false,0),L)}else S(false,1);
    colls.push({name,next:path=>next({docs:[],docChanges:()=>[{type:DB[path]?'added':'removed',doc:{id:path.split('/')[1],data:()=>JSON.parse(JSON.stringify(DB[path]))}}],metadata:{fromCache:false}})})},L);return()=>{}},
  doc:id=>docRef(name+'/'+id),add:async d=>{await wait(L);DB[name+'/'+Math.random()]=d;saveDB()},get:async()=>({docs:[]})};return q}
const fs={enablePersistence:()=>Promise.resolve(),doc:docRef,collection:coll,
  batch(){const ops=[];return{set:(r,d,o)=>ops.push(['set',r.key,d,o]),update:(r,d)=>ops.push(['update',r.key,d]),delete:r=>ops.push(['delete',r.key]),
    async commit(){await wait(L);log.push(['batch',ops.map(x=>x[1]),performance.now()|0]);if(ops.some(([o,k])=>!writable(k)||o==='set'&&k.startsWith('term_claim/')&&DB[k]))throw deny();for(const [o,k,d,opt] of ops){if(o==='delete')delete DB[k];else DB[k]=o==='set'&&!opt?.merge?d:deep(DB[k]||{},d)}saveDB();ops.forEach(([o,k])=>notify(k))}}},
  async runTransaction(fn){const tx=fs.batch();tx.get=r=>r.get();const out=await fn(tx);await tx.commit();return out}}
const ts=()=>Date.now()
const firestoreFn=()=>fs;firestoreFn.FieldValue={delete:()=>del,serverTimestamp:ts}
const auth={get currentUser(){return user},
  onAuthStateChanged(cb){setTimeout(()=>cb(user),30)},  // استعادة الحساب المحلية سريعة
  async signInAnonymously(){await wait(L);user={uid:'anon'+Math.random().toString(36).slice(2,8),isAnonymous:true};localStorage.setItem('fake-user',JSON.stringify(user));setTimeout(()=>authCb&&authCb(user))},
  async signInWithEmailAndPassword(){throw Object.assign(Error(),{code:'auth/wrong-password'})},async signOut(){user=null}}
let authCb=null;const on=auth.onAuthStateChanged;auth.onAuthStateChanged=cb=>{authCb=cb;on(cb)}
window.firebase={initializeApp(){},firestore:firestoreFn,auth:()=>auth}
})();
