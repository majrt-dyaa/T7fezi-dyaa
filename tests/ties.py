from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{window.jump=n=>{history.replaceState(null,'','#'+n);RENDER()};tickAt=Date.now()+900000;for(let i=0;i<12;i++)for(let j=1;j<=4;j++)S.raw['w'+j]['s'+i]={trip:j<4?20-i:i===11?50:i===8?7:10}
 Object.assign(S.raw.meta,{benApprove:true,benMax:3,benBonus:1})
 S.raw.wall={list:[{id:'tr',tr:'shar',t:'لقاء',at:Date.now()},{id:'lesson',t:'رحلة قائد',cat:'رحلة قائد',at:Date.now()}]}
 window.post=(opts,i)=>Object.assign({id:'b'+i,s:'s10',l:'lesson',ok:true,g:'g5',txt:'مثال',at:Date.now()},opts)
 S.ben=S.benLive=[{}, {hide:true},{ok:false},{g:'g2'},{at:Date.now()-604800000},{l:'tr'},{feat:true,ok:false}].map(post)
 setSess({g:'g5',sid:'s10'});MCACHE.v=null;jump('board')}""")
 E("""()=>{for(let i=0;i<12;i++)S.raw.w4['s'+i].trip=i<6?1:60;S.ben=S.benLive=[];MCACHE.v=null;jump('board')}""")
 names=E("$('.gainPanel').innerText")
 E("jump('board')");assert names==E("$('.gainPanel').innerText")
 print('weekly',E("Array.from({length:4},(_,i)=>[6,7,8,9,10,11].sort((a,b)=>weeklyTieKey('s'+a,i+1)-weeklyTieKey('s'+b,i+1)))"))
 E("lbWeek=4;S.raw.students.list[0].n='عبدالله بن عبدالعزيز القحطاني'")
 for scores,n in [([30,30,20],3),([30,20,20],3),([30,20,10,10],4),([30,30,30],3),([30],1),([30,20],2),([30,20,10],3)]:
  E("""scores=>{for(let i=0;i<12;i++)S.raw.w4['s'+i]={trip:scores[i]||0};MCACHE.v=null;jump('board')}""",scores)
  for w in [320,390,768,1440]:
   t.set_viewport_size(dict(width=w,height=900));t.wait_for_timeout(80)
   dims=E("""()=>[$$('.honorPodium .honorRow>div:first-of-type').map(x=>x.clientWidth),document.documentElement.scrollWidth-innerWidth,!!$('.honorPodium.trio')]""")
   assert len(dims[0])==n and min(dims[0])>=70 and not dims[1] and dims[2]==(scores==[30,20,10]),(scores,w,dims)
  print(scores,dims)
 assert not errors,errors;print(errors)
