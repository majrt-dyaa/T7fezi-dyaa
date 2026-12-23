"""تسمية النشاطين: يظهر الاسم الجديد في كل مكان، والبيانات المحفوظة بالاسم القديم تبقى كما هي."""
from real import *
OLD=('رحلة قائد','العتيق')
with sync_playwright() as p:
 b=launch(p);t=setup(b);E=t.evaluate
 E("()=>{tickAt=Date.now()+900000;window.upd=n=>{history.replaceState(null,'','#'+n);MCACHE.v=null;MEMO={};RENDER()}}")
 # بيانات قديمة كما قد تكون محفوظة: بنود وتصنيفات وسبورات بالاسمين القديمين
 E("""()=>{S.raw.meta.cats=[{k:'att',n:'الحضور',items:[{k:'trip',n:'رحلة قائد',opts:[{v:20,l:'حضور كامل'},{v:0,l:'غياب'}]},{k:'diw',n:'مع العتيق (الديوانية)',opts:[{v:10,l:'حضور كامل'}]},{k:'x',n:'بند خاص',max:5}]}]
 S.raw.meta.wallCats=['درس علمي','رحلة قائد','مع العتيق (الديوانية)']
 S.raw.wall={list:[{id:'l1',t:'الدرس الأول',cat:'درس علمي',at:1},{id:'l2',t:'رحلة قائد',cat:'رحلة قائد',at:2},{id:'l3',t:'مع العتيق',cat:'مع العتيق (الديوانية)',at:3},{id:'l4',t:'رحلة البر',cat:'رحلة قائد',at:4}]}
 S.ben=S.benLive=[{id:'b1',s:'s1',n:'محمد',g:'g2',l:'l2',txt:'فائدة',feat:true,ok:true,at:Date.now()}]}""")
 RAW="JSON.stringify([S.raw.meta.cats,S.raw.meta.wallCats,S.raw.wall])";raw=E(RAW)
 def clean(where):
  x=E("""()=>$('#view').innerHTML.replace(/(data-wc|value)="[^"]*"/g,'')+$$('#view input,#view textarea').map(e=>e.value).join()+($('#dlg')?.textContent||'')""")
  assert not any(o in x for o in OLD),where
 for pg in ('galaxy','wall','lesson/l2','lesson/l3','log','me','board'):E(f"upd('{pg}')");clean(pg)
 assert E("items().map(i=>[i.k,i.n,itemMax(i)])")==[['trip','رحلة ضياء',20],['diw','مع الفاروق (الديوانية)',10],['x','بند خاص',5]]
 E("openHowto()");assert 'رحلة ضياء' in E("$('#dlg').innerText");clean('howto');E("$('#dlg').close()")
 # التصفية ما زالت تجد السبورات القديمة
 E("upd('wall')");E("$$('[data-wc]').find(x=>x.textContent==='رحلة ضياء').click()")
 assert sorted(E("$$('.wallBook h4').map(x=>x.textContent)"))==['رحلة البر','رحلة ضياء'];E("()=>{wallCat='';upd('wall')}")
 # الإدارة: الأسماء الجديدة ظاهرة، والحفظ دون تغيير لا يبدّل المحفوظ
 E("()=>{S.staff={role:'owner',uid:'demo',n:'مدير'};delete sess().va;window.puts=[];Store.put=async(k,v)=>puts.push([k,v]);Store.merge=async(k,v)=>puts.push([k,v]);upd('wall')}");clean('staff wall')
 for tab in ('wall','set','scores','rep'):E(f"()=>{{admTab='{tab}';upd('admin')}}");clean('admin '+tab)
 E("()=>{admTab='wall';upd('admin')}");assert E("$('#wCats').value").split('\n')==['درس علمي','رحلة ضياء','مع الفاروق (الديوانية)']
 E("()=>$('#wCatsS').onclick()");assert E("puts.filter(x=>x[0]==='wall').length")==0 and E("puts.at(-1)[1].wallCats")==['درس علمي','رحلة قائد','مع العتيق (الديوانية)']
 E("()=>{puts.length=0;return $('[data-lsave=\"l2\"]').onclick()}");x=E("puts[0][1].list.find(l=>l.id==='l2')");assert (x['t'],x['cat'])==('رحلة قائد','رحلة قائد'),x
 E("()=>{puts.length=0;$('[data-lt=\"l2\"]').value='رحلة الشمال';return $('[data-lsave=\"l2\"]').onclick()}");assert E("puts[0][1].list.find(l=>l.id==='l2').t")=='رحلة الشمال'
 # تقرير ولي أمر نُشر قبل التغيير
 E("()=>{const d=parentSnap(sOf('s0'));d.att=[{k:'trip',n:'رحلة قائد'},{k:'diw',n:'مع العتيق (الديوانية)'}];PAR={t:'x',st:'ok',d};$('#view').innerHTML=vParent('x')}");clean('parent');assert 'رحلة ضياء' in E("$('#view').textContent")
 assert E(RAW)==raw
 # الافتراضي بلا بيانات محفوظة
 E("()=>{delete S.raw.meta.cats;delete S.raw.meta.wallCats;delete S.raw.wall;S.ben=S.benLive=[];S.staff=null;upd('wall')}");clean('defaults');assert 'مع الفاروق' in E("$('#view').textContent") and E("items()[0].n")=='رحلة ضياء'
 assert not errors,errors
 print('activity names ok')
