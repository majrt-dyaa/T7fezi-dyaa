"""ترتيب المكوكات بالنسبة كما في ملف التحضير: دون النقاط الإضافية، والخانة الفارغة لا تُحسب، والمسافة تتبع النسبة."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{tickAt=Date.now()+900000;window.upd=n=>{history.replaceState(null,'','#'+n);MCACHE.v=null;MEMO={};RENDER()}
 S.raw.meta.rescueOn=false;S.raw.meta.cats=[{k:'a',n:'الحضور',items:[{k:'trip',n:'الرحلة',max:25},{k:'hal',n:'الحلقة',max:40}]}]
 for(let j=1;j<=4;j++)S.raw['w'+j]={}
 // g1: عضوان ٦٥/٦٥ و٣٠/٦٥. g2: عضو كامل في برنامج واحد فقط، والآخر بلا رصد.
 S.raw.w1={s0:{trip:25,hal:40},s6:{trip:10,hal:20},s1:{trip:25},s2:{trip:0,hal:40},s3:{hal:20,_mx:20}};upd('board')}""")
 near=lambda a,b:abs(a-b)<1e-6
 assert near(E("gRate('g1',[1])"),100*(1+30/65)/2)
 assert near(E("gRate('g2',[1])"),100) and near(E("gRate('g3',[1])"),100*40/65) and near(E("gRate('g4',[1])"),100) and E("gRate('g5',[1])")==0
 assert E("reach([1])")==65 and near(E("gStats('g2').win"),65)
 # النقاط الإضافية للطالب وحده: ترفع مجموعه ولا تحرّك مكوكه
 a=E("[sTotal('s0'),gStats('g1').win]");E("()=>{S.raw.bonus={list:[{id:'x',s:'s0',w:1,v:10,k:'oth'}]};upd('board')}")
 c=E("[sTotal('s0'),gStats('g1').win]");assert c[0]==a[0]+10 and c[1]==a[1],(a,c)
 # المسافة تنمو مع الأسابيع، والترتيب ترتيب النسب
 E("()=>{for(let j=2;j<=4;j++)for(let i=0;i<12;i++)S.raw['w'+j]['s'+i]={trip:i%6*5,hal:40-i%6*3};upd('groups')}")
 for g in range(1,7):
  w=E("g=>[1,2,3,4].map(n=>gStats(g,[1,2,3,4].slice(0,n)).win)",f'g{g}');assert w==sorted(w),(g,w)
 assert E("(R=>R.every((x,i)=>!i||R[i-1].pct>=x.pct-1e-9))(ranked())")
 # الواجهات تعرض النسبة
 E("()=>{setSess({g:'g1',sid:'s0'});upd('board')}");E("()=>{const x=$$('button').find(b=>/المجموعات|المركبات/.test(b.textContent)&&b.closest('.honorTools'));x.click()}")
 t.wait_for_timeout(200);txt=E("$('#view').innerText");assert 'النسبة' in txt and '٪' in txt and 'المتوسط' not in txt,txt[:400]
 E("upd('group/g1')");assert 'نسبة الفريق' in E("$('.shuttleReadout').innerText")
 # لا نسبة في الصفحة عند الإخفاء
 E("()=>{S.raw.meta.hide=true}")
 for pg in ('board','groups','group/g1','galaxy','log'):E(f"upd('{pg}')");assert '٪' not in E("$('#view').textContent"),pg
 assert not errors,errors
 print('percent ranking ok')
