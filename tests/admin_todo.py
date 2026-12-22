"""المطلوب الآن: كل مهمة تظهر عند الحاجة وتختفي بعدها، والمشرف لا يرى ما ليس له."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b,staff=True);E=t.evaluate
 E("""()=>{tickAt=Date.now()+9e6;window.upd=(h='admin/dash')=>{history.replaceState(null,'','#'+h);MCACHE.v=null;MEMO={};RENDER()}
 S.staff={role:'owner',uid:'demo',n:'مدير'};S.raw.meta.start=dISO(new Date(Date.now()-(4*7+1)*864e5));S.raw.meta.hide=false;S.ben=S.benLive=[]
 window.fill=(w,n)=>{S.raw['w'+w]={};for(const s of ST().slice(0,n))S.raw['w'+w][s.id]={trip:20}};const N=ST().length;for(let w=1;w<=5;w++)fill(w,N)
 S.raw.meta.upTo=5;upd()}""")
 T=lambda:E("$('.todo').innerText")
 assert E("curWeek()")==5 and 'كل شيء جاهز' in T(),T()
 E("()=>{S.raw.meta.upTo=4;upd()}");assert 'الأسبوع ٥ جاهز للاعتماد' in T() and 'اكتمل' in T();E("$('.todo .primary').click()");t.wait_for_timeout(200);assert E("!!$('#vNext')")
 E("()=>{fill(5,ST().length-2);upd()}");assert 'جاهز' not in T() and 'بقي طالبان بلا رصد' in T(),T()
 E("()=>{fill(5,0);upd()}");assert 'لم يُرصد أحد' in T()
 E("()=>{S.raw.meta.upTo=3;upd()}");x=T();assert x.index('الأسبوع ٤ جاهز')<x.index('رصد الأسبوع ٥')
 E("()=>{S.raw.meta.upTo=0;upd()}");assert 'فور الرصد' in T()
 E("()=>{S.raw.meta.hide=true;S.raw.meta.benApprove=true;S.raw.wall={list:[{id:'l1',t:'درس',cat:'درس علمي',at:1}]};S.ben=S.benLive=[1,2].map(i=>({id:'b'+i,s:'s1',n:'محمد',g:'g2',l:'l1',txt:'<b>نص</b>',at:i}));upd()}")
 assert 'فائدتان تنتظران موافقتك' in T() and '<b>' in T() and 'مخفية' in T()
 for w in (320,390,1440):t.set_viewport_size(dict(width=w,height=900));assert E("document.documentElement.scrollWidth<=innerWidth&&$$('.todo button').every(b=>b.offsetHeight>=44)"),w
 # مشرف المجموعة: مهام مجموعته فقط
 E("()=>{S.raw.groups={list:G().map(g=>({...g,sups:g.id==='g1'?['demo']:[]}))};S.staff.role='sup';upd()}");x=T();assert 'اعتماد' not in x and 'موافقتك' not in x and 'مخفية' not in x and 'رصد الأسبوع ٥' in x,x
 assert not errors,errors
 print('admin todo ok')
