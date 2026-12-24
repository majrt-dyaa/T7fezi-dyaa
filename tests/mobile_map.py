"""خريطة السباق على الجوال: المركبات داخل الإطار، وأسماؤها ظاهرة بلا تراكب، ومركبة الطالب ظاهرة دائمًا، والأسماء كاملة في الشاشة المسطحة."""
from real import *
READ="""()=>{const F=$('.smap').getBoundingClientRect(),L=$$('.smship').map(n=>{const l=n.querySelector('.lb'),r=l.getBoundingClientRect(),h=n.getBoundingClientRect()
 return{id:n.dataset.g,on:l.style.opacity==='1',own:!!l.querySelector('i'),b:[r.left,r.top,r.right,r.bottom],x:h.left-F.left,y:h.top-F.top}})
 const on=L.filter(l=>l.on),bad=[];for(let i=0;i<on.length;i++)for(let j=i+1;j<on.length;j++){const a=on[i].b,b=on[j].b;if(a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1])bad.push(on[i].id+'×'+on[j].id)}
 const buttons=$('.smap .sm-ui').getBoundingClientRect()
 for(const l of on)if(l.b[0]<F.left||l.b[2]>F.right||l.b[1]<F.top||l.b[3]>buttons.top)bad.push('خارج الإطار '+l.id)
 return{bad,shown:on.length,own:on.some(l=>l.own),ships:L.length,inside:L.every(l=>l.x>8&&l.x<F.width-8&&l.y>8&&l.y<F.height-60)}}"""
with sync_playwright() as p:
 b=launch(p);t=setup(b,q=1);E=t.evaluate
 E("()=>{tickAt=Date.now()+900000;window.upd=()=>{MCACHE.v=null;MEMO={};RENDER()};setSess({g:'g1',sid:'s0'});history.replaceState(null,'','#galaxy');upd()}")
 def check(w,least,h=844):
  t.set_viewport_size({'width':w,'height':h});E("upd()");t.wait_for_timeout(450);E("()=>{$('.smap').scrollIntoView({block:'center'});window.dispatchEvent(new Event('resize'))}");E("()=>$('[data-sm=fit]')?.click()");t.wait_for_timeout(900)
  r=E(READ);assert not r['bad'] and r['own'] and r['inside'] and r['shown']>=least,(w,r)
  assert E("document.documentElement.scrollWidth<=innerWidth"),w
  return r
 assert E("!!$('.smap')")
 # والإطار لا يعتمد على آخر وضع للخريطة
 for w in (320,390,430,320,390,320):check(w,6)
 # تعادل تام: تتجاور المركبات ويبقى اسم الطالب، ولا تتراكب الأسماء
 E("()=>{for(let j=1;j<=4;j++)for(const s in S.raw['w'+j])S.raw['w'+j][s]={trip:70}}");check(390,3)
 # أسماء طويلة
 E("()=>{S.raw.groups={list:G().map((g,i)=>({...g,n:'مركبة السائرون إلى القرآن '+(i+1)}))}}");check(320,1)
 # البداية: لا نقاط بعد
 E("()=>{for(let j=1;j<=4;j++)S.raw['w'+j]={}}");check(390,1)
 # الشاشة المسطحة: الاسم لا يُقص بسبب رقم المركز
 b.close();b=launch(p);t=setup(b);E=t.evaluate
 for w in (360,390,430):
  t.set_viewport_size({'width':w,'height':844});E("()=>{setSess({g:'g1',sid:'s0'});emit()}");t.wait_for_timeout(300)
  r=E("""()=>{const o=$('.race').getBoundingClientRect();return $$('.race .lname').map(e=>[e.textContent,e.scrollWidth<=e.clientWidth+1,e.getBoundingClientRect().bottom<=o.bottom])}""")
  assert len(r)==6 and all(x[1] and x[2] for x in r),(w,r)
 # «هذا الأسبوع» مختصر على الجوال وروابطه تكفي للمس
 r=E("()=>({h:$('.weekBrief').offsetHeight,tap:$$('.weekBrief a').every(a=>a.offsetHeight>=44)})");assert r['h']<190 and r['tap'],r
 assert not errors,errors
 b.close();print('mobile map ok')
