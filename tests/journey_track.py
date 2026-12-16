"""المسار الحالي في رحلتي، والرصد السابق في أسبوعه مع مطابقة المجموع."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+900000;history.replaceState(null,'','#me')
 // الشرعي قبل النقل إلى القراءة، ثم أُزيل التعيين. الصفر رصد فعلي.
 S.raw.w1.s0={trip:79,shar:6}
 S.raw.w2.s0={trip:15,read:8,listen:0}
 S.raw.w3.s0={trip:5,shar:null,read:''}
 S.raw.w4.s0={trip:20,shar:8,read:6,listen:5}
 S.raw.bonus.list=[{w:2,s:'s0',v:2.5,k:'gen'}]
 const recorded=[[],['shar'],['read','listen'],[],['shar','read','listen']]
 MEMO={};window.baseline=sTotal('s0')
 window.verifyTrack=(key,hidden)=>{
  const found=root=>TRACKS().filter(x=>root.textContent.includes(x.n)).map(x=>x.k).join()
  const want=trOf(key)?.k||''
  const link=$('.journey a[href^="#track/"]')
  if((link?.hash||'')!==(want?'#track/'+want:'')||!!$('#jWeek')===hidden)return false
  if(hidden&&found($('.journey'))!==want)return false
  if(!hidden){
   $('#jLog').open=true
   for(const button of $$('[data-jweek]')){
    button.click()
    const w=Number(button.dataset.jweek),panel=$('#jWeek')
    const expected=TRACKS().filter(i=>i.k===want||recorded[w].includes(i.k)).map(i=>i.k).join()
    if(found(panel)!==expected)throw Error('week '+w+' expected '+expected+' got '+found(panel))
    const rows=$$(':scope > .jRow',panel)
    const number=el=>parseFloat(toLatin(el.textContent.replace('✓','').trim()))
    const total=number(rows.pop().lastElementChild)
    const sum=rows.reduce((n,row)=>n+(number(row.lastElementChild)||0),number($('summary bdi',panel)))
    if(sum!==sWeek(w,'s0')||total!==sum||(w===1&&sum!==85))throw Error('week '+w+' sum '+sum+' total '+total)
   }
  }
  $('.jFoot [data-act=howto]').click()
  const valid=found($('#dlg'))===want&&$('#dlg').textContent.includes('المسارات التطويرية')===!!want
  $('#dlg').close()
  return valid&&sTotal('s0')===baseline&&document.documentElement.scrollWidth<=innerWidth
 }
}""")
 for w in (320,390,1440):
  t.set_viewport_size(dict(width=w,height=844))
  for preview in (False,True):
   for hidden in (False,True):
    E("""([va,h])=>{S.staff=va?{role:'owner'}:null;setSess({sid:'s0',g:'g1',va});S.raw.meta.hide=h;MCACHE.v=null}""",[preview,hidden])
    for key in ['shar','read','listen','','removed']:
     E("k=>{window.previousJourney=$('.journey');sOf('s0').tr=k;emit()}",key)
     t.wait_for_function("!!$('.journey')&&$('.journey')!==previousJourney",timeout=5000)
     assert E("([k,h])=>verifyTrack(k,h)",[key,hidden]),(w,preview,hidden,key)
  print(w,'ok')
 assert E("()=>{setSess(null);openHowto();return TRACKS().every(x=>$('#dlg').textContent.includes(x.n))}")
 assert not errors,errors
