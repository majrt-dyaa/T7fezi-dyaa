from pathlib import Path
from playwright.sync_api import sync_playwright
import json
errors=[]
def launch(p):
 return p.chromium.launch(executable_path=__import__("shutil").which("chromium"),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
def setup(b,q=0,hide=False,staff=False,track=False):
 t=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce')
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.set_default_timeout(40000)
 doc=(Path(__file__).resolve().parents[1]/"term.html").read_text()
 t.route('**/*',lambda r:r.fulfill(content_type='text/html',body=doc) if r.request.is_navigation_request() else r.abort())
 t.add_init_script("""let ls=localStorage;if(!ls.getItem('majrah-term-demo-v3')){ls.setItem('majrah-gfx-q',%s);ls.setItem('majrah-term-sess',JSON.stringify({g:'g1',sid:'s0'}));ls.setItem('majrah-term-view','%s');ls.setItem('majrah-term-rev','4')
 const list=Array.from({length:12},(_,i)=>({id:'s'+i,g:'g'+(i%%6+1),n:['سالم','محمد','عبدالله','يحيى','سعد','فيصل','ماجد','حسين','بدر','علي','عمر','راشد'][i]}))
 const term={students:{list},meta:{rkMax:1200,name:'الترم الثاني',start:new Date(Date.now()-22*86400000).toISOString().slice(0,10),weeks:16,upTo:4,hide:%s},bonus:{list:[]},auctions:{list:[]}}
 for(let j=1;j<=4;j++)term['w'+j]=Object.fromEntries(list.map(({id},i)=>[id,{trip:[105,95,79,65,52,48,72,95,79,65,52,48][i]}]))
 ls.setItem('majrah-term-demo-v3',JSON.stringify({term,bids:[],ben:[],secret:{}}))
 if(%s)sessionStorage.setItem('majrah-term-demo-v3-staff',JSON.stringify({n:'مشرف',admin:true,id:'test'}))}"""%(q,'track' if track else 'map',json.dumps(hide),json.dumps(staff)))
 t.goto('http://localhost/term.html?demo#galaxy')
 t.wait_for_timeout(400)
 if errors:print(errors[:3])
 t.evaluate("document.querySelector('.sp-skip')?.click()")
 t.evaluate("document.fonts.ready")
 t.wait_for_timeout(400)
 return t
