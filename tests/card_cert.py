"""بطاقة المشاركة والشهادة: الصورة المعروضة هي المشاركة، والأسماء الطويلة تتسع، ولا شيء يُرسم والنتائج مخفية، وألوان الرسم كاملة."""
from real import *
LONG='عبدالرحمن بن عبدالعزيز العبداللطيف'
CERT="""()=>{document.getElementById('cc')?.remove();const x=document.createElement('div');x.id='cc';x.innerHTML=certHTML(sOf('s0'));document.body.append(x)
 const q=s=>x.querySelector(s),R=s=>q(s).getBoundingClientRect(),c=R('.cert'),i=q('.in'),n=q('.nm'),f=R('.ft')
 const r={over:i.scrollHeight>i.clientHeight+1||i.scrollWidth>i.clientWidth+1,gap:f.top>=q('.ft').previousElementSibling.getBoundingClientRect().bottom,inside:R('.ver').bottom<c.bottom&&f.left>=c.left&&f.right<=c.right,name:n.scrollWidth<=n.clientWidth+1,title:x.querySelectorAll('.sg')[1].textContent.includes('رئيس لجنة التحفيز والمتابعة'),medals:x.querySelectorAll('.bdg svg.md').length}
 x.remove();return r}"""
OK={'over':False,'gap':True,'inside':True,'name':True,'title':True}
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 # كل تدرّج أو قصّ يستعمله المشهد والأوسمة معرّف مرة واحدة داخل التعريفات المشتركة التي تبقى وقت الطباعة
 miss=E("""()=>{const h=certHTML(sOf('s0'))+Medal.names.map(n=>Medal.svg(n,1)).join('')
  return[...new Set([...h.matchAll(/url\\(#([\\w-]+)\\)/g)].map(m=>m[1]))].filter(i=>document.querySelectorAll('#artDefs #'+i).length!==1||document.querySelectorAll('[id="'+i+'"]').length!==1)}""")
 assert miss==[],miss
 assert E("certHTML(sOf('s0'))===certHTML(sOf('s0'))")
 # البطاقة في رحلتي
 for w in (320,390,1280):
  t.set_viewport_size({'width':w,'height':844});E("()=>{setSess({g:'g1',sid:'s0'});location.hash='me';emit()}");t.wait_for_timeout(500)
  E("()=>{for(let d=$('#cardView').closest('details');d;d=d.parentElement.closest('details'))d.open=true}")
  t.wait_for_function("$('#cardView').getContext('2d').getImageData(540,20,1,1).data[3]===255")
  r=E("()=>{const q=$('#cardView').getBoundingClientRect();return{wide:document.documentElement.scrollWidth>innerWidth,fit:q.left>=0&&q.right<=innerWidth&&q.width>200,ratio:Math.abs(q.width/q.height-.8)<.01}}")
  assert r=={'wide':False,'fit':True,'ratio':True},(w,r)
 a=E("$('#cardView').getAttribute('aria-label')");assert 'سالم' in a and 'نقطة' in a and 'رتبة' in a,a
 # جسم المركبة مرسوم بلونه الفاتح، وليس شفافًا
 px=E("[...$('#cardView').getContext('2d').getImageData(270,345,1,1).data]");assert min(px[:3])>150,px
 # المشاركة: نفس الصورة المعروضة
 same=E("""async()=>{const v=$('#cardView').toDataURL();let f
  Object.defineProperty(navigator,'canShare',{value:()=>true,configurable:true});Object.defineProperty(navigator,'share',{value:async d=>{f=d.files[0]},configurable:true})
  await shareCard();const i=await createImageBitmap(f),c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);return[f.type,i.width,i.height,c.toDataURL()===v]}""")
 assert same==['image/png',1080,1350,True],same
 # الشهادة: أطول اسم وكل الأوسمة، ولا شيء يخرج عن الصفحة أو يتراكب
 t.set_viewport_size({'width':1280,'height':900})
 r=E(CERT);n=r.pop('medals');assert r==OK and n==E("badges('s0').filter(b=>b[3]).length"),(n,r)
 E("n=>{S.raw.students.list.find(x=>x.id==='s0').n=n;window._b=badges;badges=()=>Medal.names.map(m=>['x',m,'',true]);MCACHE.v=null;MEMO={}}",LONG)
 r=E(CERT);n=r.pop('medals');assert n==19 and r==OK,(n,r)
 assert E("async()=>(await drawCard(sOf('s0'))).width")==1080
 # بلا أوسمة: لا يظهر صفر
 z=E("()=>{badges=()=>[];const r=cardText(sOf('s0'));badges=window._b;return r}");assert 'أوسمة' not in z,z
 # الطباعة: التعريفات ظاهرة لمحرك الطباعة وبقية الصفحة مخفية
 E("()=>{window.print=()=>{};printCerts([sOf('s0')])}");t.emulate_media(media='print')
 r=E("[getComputedStyle($('#artDefs')).display,getComputedStyle($('#view')).display,getComputedStyle($('#printBox')).display]");assert r==['block','none','block'],r
 t.emulate_media(media='screen');t.wait_for_timeout(900)
 # النتائج المخفية: لا بطاقة ولا مشاركة
 r=E("""async()=>{S.raw.meta.hide=true;MCACHE.v=null;MEMO={};emit();await new Promise(r=>setTimeout(r,400));let n=0;const o=drawCard;drawCard=async s=>{n++;return o(s)}
  await shareCard();await showCard();drawCard=o;return[journeyVisible(),!!$('#cardView'),n]}""")
 assert r==[False,False,0],r
 assert not errors,errors
 b.close();print('card cert ok')
