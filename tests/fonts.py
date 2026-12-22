"""خط ثمانية محمّل فعلًا في العناوين والنص، والعلامات الناقصة لها بديل، ولا نص مقصوص ولا تجاوز أفقي."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("async()=>{await Promise.all(['400 16px thmanyahsans','700 16px thmanyahsans','700 16px thmanyahserifdisplay'].map(f=>document.fonts.load(f,'ضياء')));await document.fonts.load('400 16px Marks','٫')}")
 assert E("[...document.fonts].filter(f=>/^['\"]?(thmanyah|Marks)/.test(f.family)&&f.status==='loaded').length")>=4
 assert E("!/\\b(Plex|Messiri)\\b/.test([...document.querySelectorAll('style')].map(x=>x.textContent.replace(/\\/\\*[^]*?\\*\\//g,'').replace(/base64,[^)]*/g,'')).join())")
 for staff in (False,True):
  if staff:E("()=>{S.staff={role:'owner',uid:'demo',n:'مدير'};MCACHE.v=null}")
  pages=['me','galaxy','groups','board','wall','log'] if not staff else E("ADM.map(x=>'admin/'+x[0]).filter(x=>x!=='admin/auc')")
  for w in (320,390,1440):
   t.set_viewport_size(dict(width=w,height=844))
   for page in pages:
    E("k=>{location.hash=k}",page);t.wait_for_timeout(300)
    bad=E("""()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth)o.push('overflow')
     for(const e of $$('#view :is(button,h2,h3,h4,.btn),#botnav button')){if(!e.offsetWidth)continue;const c=getComputedStyle(e)
      if(!/thmanyah/.test(c.fontFamily))o.push('font '+c.fontFamily+' '+e.textContent.slice(0,20))
      if(c.overflowX==='hidden'&&c.textOverflow!=='ellipsis'&&e.scrollWidth>e.clientWidth+1)o.push('cut '+e.textContent.slice(0,30))}
     return o}""")
    assert not bad,(w,page,bad[:5])
 assert not errors,errors
 print('fonts ok')
