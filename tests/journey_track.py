"""رحلتي تعرض المسار المعيّن فقط، وتبقى الحسابات مستقلة عن العرض."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+900000;history.replaceState(null,'','#me')
 for(let w=1;w<=4;w++)Object.assign(S.raw['w'+w].s0,{shar:8,read:6,listen:5})
 MEMO={};window.baseline=sTotal('s0')
 window.verifyTrack=(key,hidden)=>{
  const found=root=>TRACKS().filter(x=>root.textContent.includes(x.n)).map(x=>x.k).join()
  const want=trOf(key)?.k||''
  if(found($('.journey'))!==want||!!$('#jWeek')===hidden)throw Error('unexpected track '+found($('.journey'))+' wanted '+want)
  if(!hidden){
   $('#jLog').open=true
   for(const button of $$('[data-jweek]')){
    button.click()
    if(found($('#jWeek'))!==want||!$('#jWeek').textContent.includes('مجموع الأسبوع'))throw Error('unexpected track '+found($('.journey'))+' wanted '+want)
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
