"""الاسم الظاهر «مركبة» في كل الصفحات، والأسماء المحفوظة «مكوك …» تُعرض به. ولا بقايا تذكير في الجمل."""
import re
from real import *
BAD=re.compile(r'مكوك|هذا المركبة|المركبة (?:البطل|الأول|الثاني|الحالي|المتصدّر)(?![ء-يًٌٍَُِّْ])|مركبتكم جاهز(?!ة)|المركبة الأقوي')
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("""()=>{const k='majrah-term-demo-v3',d=JSON.parse(localStorage.getItem(k)),o=['العطاء','الرضا','الإحسان','الوفاء','الهمّة','الضياء']
 d.term.groups={list:o.map((x,i)=>({id:'g'+(i+1),n:'مكوك '+x,c:'#4FB3AE',e:'🪐',fb:0,sz:0,code:1}))}
 d.term.hall={list:[{id:'h1',t:'الترم الأول',champ:'مكوك العطاء',stars:['سالم'],at:1}]};d.term.duels={list:[{id:'d1',a:'g1',b:'g2',w:2,r:10,at:1},{id:'d2',a:'g3',b:'g4',w:4,r:10,at:1}]}
 d.term.auctions={list:[{id:'a1',t:'boost',k:'b1',st:'open',min:1,ends:Date.now()+9e6,at:1}]};localStorage.setItem(k,JSON.stringify(d))}""")
 seen=0
 def scan(where):
  global seen
  x=E("""()=>{const o=[document.body.innerText];document.querySelectorAll('#view *,#dlg *,header *,nav *').forEach(e=>{for(const a of ['aria-label','title','placeholder'])if(e.hasAttribute(a))o.push(e.getAttribute(a));if(e.tagName==='DETAILS'||e.tagName==='SECTION')o.push(e.textContent)});return o.join('\\n')}""")
  m=BAD.search(x);assert not m,(where,x[max(0,m.start()-60):m.end()+40]);seen+=x.count('مركب')
 for role in ('student','guest','owner'):
  E("r=>{const k='majrah-term-demo-v3-staff';r==='owner'?sessionStorage.setItem(k,JSON.stringify({n:'مدير',role:'owner',uid:'demo'})):sessionStorage.removeItem(k);r==='student'?localStorage.setItem('majrah-term-sess',JSON.stringify({g:'g1',sid:'s0'})):localStorage.removeItem('majrah-term-sess')}",role)
  t.reload();t.wait_for_function("S.ready&&S.raw.groups");t.wait_for_timeout(300)
  assert E("G().map(g=>g.n)")[0]=='مركبة العطاء' and E("S.raw.groups.list[0].n")=='مكوك العطاء'
  pages=['galaxy','groups','group/g1','station','board','wall','log','me','join','join/g1']+(['admin/'+x for x in E("ADM.map(x=>x[0])")] if role=='owner' else [])
  for hide in (False,True):
   E("h=>{S.raw.meta.hide=h;MCACHE.v=null;MEMO={}}",hide)
   for g in pages:
    E("h=>{$('#dlg')?.open&&$('#dlg').close();location.hash=h}",g);t.wait_for_timeout(120);scan((role,hide,g))
  E("openHowto()");scan((role,'howto'))
 assert seen>200,seen
 # حفظ المدير لا يكسر الاسم، والأسماء الخاصة لا تتغيّر
 assert E("['مكوك العطاء','مكوكنا','نجم العطاء','فريق مكوك'].map(shipName)")==['مركبة العطاء','مكوكنا','نجم العطاء','فريق مكوك']
 assert not errors,errors
 b.close();print('ship name ok',seen)
