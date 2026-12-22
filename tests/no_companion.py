"""ميزة الرفيق مُزالة من كل الصفحات، ونقاطها المسجّلة سابقًا باقية في المجموع."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{S.raw.meta.bud=[{a:'s0',b:'s6'}];S.raw.meta.msn=[{w:4,t:'مهمة',p:5}];S.raw.meta.upTo=0
 window.pts0=(MEMO={},MCACHE.v=null,sTotal('s0'));S.raw.w1.s0._bud={p:3,b:'s6'};S.raw.w2.s0._bud=1;MEMO={};MCACHE.v=null}""")
 assert E("sTotal('s0')-pts0")==6
 word=r"/رفيق|الرفقة|راجع(ت)? مع/"
 for staff in (False,True):
  if staff:E("()=>{S.staff={role:'owner',uid:'demo',n:'مدير'};MCACHE.v=null}")
  pages=['me','galaxy','groups','board','wall','log','group/g1'] if not staff else E("ADM.map(x=>'admin/'+x[0]).filter(x=>x!=='admin/auc')")
  for page in pages:
   E("k=>{location.hash=k}",page);t.wait_for_timeout(300)
   if page=='me':E("()=>{$$('.journey details').forEach(d=>d.open=true)}")
   assert not E(f"{word}.test($('#view').outerHTML)"),page
 E("openHowto()");assert not E(f"{word}.test($('#dlg').textContent)");E("$('#dlg').close()")
 # حفظ الإعدادات وتعليم المهمة ما زالا يعملان، ولا يلمسان بيانات الرفيق المخزّنة.
 E("async()=>{await Store.merge('meta',{bud:[{a:'s0',b:'s6'}],msn:[{w:4,t:'مهمة',p:5}]});location.hash='admin/plus'}");t.wait_for_selector('#plusSave');t.click('#plusSave');t.wait_for_timeout(300)
 assert E("JSON.stringify(S.raw.meta.bud)")=='[{"a":"s0","b":"s6"}]'
 E("()=>{location.hash='admin/mis'}");t.wait_for_selector('[data-mx="s0|_msn"]');t.click('[data-mx="s0|_msn"]');t.wait_for_timeout(400)
 assert E("S.raw.w4.s0._msn.p")==5
 assert not errors,errors
 print('no companion ok')
