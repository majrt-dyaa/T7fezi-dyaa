from real import *
def check(t,staff,q,track):
 E=t.evaluate
 def hide(h):
  E("async h=>await Store.merge('meta',{hide:h})",h);t.wait_for_timeout(170)
 def route(n):
  E("n=>{history.replaceState(null,'','#'+n);RENDER()}",n)
 def probe(k):
  hits=E("""()=>{const v=document.querySelector('#view'),re=/٣٥٤|٤٢٠|ملّاح نجمي|الدبران|سهيل|قائد مركبة/;return [v.textContent.match(re)?.[0],Array.from(v.querySelectorAll('[data-n],[aria-label],[title]')).map(e=>[e.dataset.n,e.title,e.ariaLabel].join(' ')).filter(a=>re.test(a)||/\b(354|420)\b/.test(a)).slice(0,2)]}""")
  if not staff and (hits[0] or hits[1]):raise AssertionError((q,track,k,hits))
 for page in ['galaxy','groups','group/g1','board','log','me','wall']+(['admin'] if staff else []):
  route(page);probe('initial'+page)
  hide(False);assert E('canSee()')
  if page=='galaxy' and not staff:assert E("$('.studentFlight').innerText.includes('٣٥٤')")
  hide(True);assert E('canSee()')==staff
  probe(page)
 route('galaxy')
 if not staff:
  assert E("$('.flWait')!==null && !$('.flShip')")
  assert E("""()=>{let s=Flight.panel(ST()[0],G()[0],ranked()),f=GFX.sOf;try{GFX.sOf=()=>{throw new Error('position')};return s===Flight.panel(ST()[0],G()[0],[{id:'g1',win:519.7}])}finally{GFX.sOf=f}}""")
  E("document.querySelector('[data-act=allstops]').click()");t.wait_for_timeout(150)
  assert E("document.activeElement.matches('.col.mid')")
  if q:assert E("!!$('.sm-gl')")
 if q and not track:
  def focus():E("GFX.map().focus('g1')")
  def card():return E("$('.sm-card').textContent")
  focus();assert ('٣٥٤' in card())==staff
  hide(False);assert '٣٥٤' in card()
  hide(True);assert ('٣٥٤' in card())==staff
  for how in ['close','fit']:
   hide(False);focus();E("document.querySelector('[data-sm="+how+"]').click()");hide(True);assert not card()
  hide(False);focus();route('groups');hide(True);route('galaxy');assert ('٣٥٤' in card())==staff
  hide(False);E("GFX.map().reveal(ranked([1]),ranked(),4)");t.wait_for_timeout(1200);hide(True)
  if not staff:assert not E("$('.sm-cap').textContent")
  t.wait_for_timeout(1850)
  if not staff:assert not E("$('.sm-cap').textContent")
  hide(False);E("GFX.map().reveal(ranked([1]),ranked(),4)");t.wait_for_timeout(1950);hide(True)
  if not staff:assert not E("$('.sm-cap').textContent || $('.smship .lb').textContent.includes('٣٥٤')")
 if not q:
  t.emulate_media(reduced_motion='no-preference')
  for phase in ['on','fade','general','expired']:
   hide(False)
   E("""p=>{toast('ملّاح نجمي',false,{res:1});confetti({res:1});if(p==='fade')$('#toast').classList.remove('on');if(p==='general')toast('عام')}""",phase)
   if phase=='expired':t.wait_for_timeout(3650)
   E("async()=>{await Store.merge('meta',{hide:true})}")
   if phase=='general':assert E("$('#toast').textContent==='عام'")
   elif phase!='expired':assert E("$('#toast').textContent.includes('ملّاح')")==staff
   if not staff:assert E("!$('.stx[data-res]')&&!$('#toast').dataset.res")
   t.wait_for_timeout(530)
   if not staff:assert E("!$('.stx[data-res]')&&!$('#toast').dataset.res")
  E("""()=>{for(let j=1;j<5;j++)S.raw['w'+j]={};S.raw.bonus={list:[{s:'s0',v:42,w:1}]};RENDER()}""")
  if not staff: assert E("!$('.flBar')&&!$('.flShip')")
  for tied in [True,False]:
   r=E("""tie=>{S.raw.w3={s0:{trip:20},s1:{trip:tie?20:5}};RENDER();let d={a:'g1',b:'g2',r:20,w:3};return [duelState(d),duelCard(d)]}""",tied)
   E("S.raw.duels={list:[{a:'g1',b:'g2',w:3,r:20}]}")
   route('group/g1')
   assert E("!!$('#view .pageWait')")!=staff
   if not staff:
    assert E("$('#view .pageWait').textContent.includes('نتيجة التحدي تنتظر الإعلان')&&!$('#view .won')&&!/فاز|تعادل/.test($('#view').textContent)")
    route('group/g3');assert E("!$('#view .pageWait')")
   assert r[0]['done'] and (not r[0]['win'])==tied,r[0]
   assert ('نتيجة التحدي تنتظر الإعلان' in r[1])!=staff
   if not staff:assert not any(x in r[1] for x in ['فاز ','تعادل','duel won'])
  if staff:
   E("toast('ترقية',false,{res:1});S.staff=null;emit()");assert E("!$('#toast').textContent")
 assert not errors,errors[:2]
 print('passed',staff,q,track,flush=True)
with sync_playwright() as p:
 b=launch(p)
 for q,track in [(0,False),(1,False),(1,True)]:
  for staff in [False,True]:
   t=setup(b,q,True,staff,track);check(t,staff,q,track);t.close()
