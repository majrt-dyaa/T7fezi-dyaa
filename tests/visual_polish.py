"""عبارة الإطلاق داخل الشاشة ولا يغطيها العنوان، ورؤوس الصفحات لا ترث الشريط العلوي، وترقيم عربي في القاعة."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 t.emulate_media(reduced_motion='no-preference')
 E("document.documentElement.classList.remove('introSeen')")
 for w,h in ((320,568),(390,844),(1440,900)):
  t.set_viewport_size(dict(width=w,height=h))
  for word,cls in (('٣','cd'),('انطلاق!','cd go')):
   r=E("""([word,cls])=>{const s=document.createElement('div');s.id='splash';s.className=cls;s.innerHTML='<div class="sp-count"><small>العد التنازلي للإطلاق</small><b><i style="font-style:normal">'+word+'</i></b></div>'
    s.style.display='block';document.body.append(s);for(const x of s.getAnimations({subtree:true}))x.finish();const a=$('i',s).getBoundingClientRect(),g=$('small',s).getBoundingClientRect(),q=$('b',s).getBoundingClientRect();s.remove();return [a.left,innerWidth-a.right,q.top-g.bottom]}""",[word,cls])
   assert min(r[:2])>=8 and r[2]>=8,(w,word,r)
  for page in ('groups','board','wall','log'):
   E("k=>{location.hash=k}",page);t.wait_for_selector('.skyTitle');t.wait_for_timeout(250)
   x=E("()=>$$('main header').map(e=>{const c=getComputedStyle(e);return [c.position,c.backgroundColor,c.backgroundImage]})")
   assert x and all(v[0]=='static' and v[1]=='rgba(0, 0, 0, 0)' and v[2]=='none' for v in x),(page,x)
   assert E("getComputedStyle($('body>header')).position")=='sticky'
   assert E("document.documentElement.scrollWidth<=innerWidth"),(w,page)
 E("()=>{S.raw.hall={list:[{y:'١٤٤٦',t:'ترم',champ:'مكوك',stars:['سالم','بدر']}]};MCACHE.v=null;MEMO={};emit()}")
 t.wait_for_selector('.archiveHall ol')
 assert E("getComputedStyle($('.archiveHall ol')).listStyleType")=='arabic-indic'
 assert not errors,errors
 print('ok')
