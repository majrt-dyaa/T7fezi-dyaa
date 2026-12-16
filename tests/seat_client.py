"""اختبار عمليات عميل Firestore على بديل محلي. لا يفسر قواعد الخادم."""
from real import *
with sync_playwright() as p:
 b=launch(p);t=setup(b)
 code=(Path(__file__).resolve().parents[1]/'term.html').read_text()
 start=code.index('async function seat(op,')
 source=code[start:code.index('async function restoreSeat',start)]
 t.evaluate("""async source=>{
  const records=new Map(), batches=[]
  const au={currentUser:{uid:'device',isAnonymous:true}}
  let onDenied=null
  const deny=()=>{throw Object.assign(Error(),{code:'permission-denied'})}
  const fs={
    doc:key=>({key,get:async()=>({data:()=>records.get(key)}),set:async data=>{records.set(key,data)}}),
    batch(){
      const ops=[]
      return {
        set:(r,d)=>ops.push(['set',r.key,d]),
        update:(r,d)=>ops.push(['update',r.key,d]),
        delete:r=>ops.push(['delete',r.key]),
        async commit(){
          batches.push(ops)
          if(ops.some(([op,key])=>op==='set'&&records.has(key)))deny()
          // محاكاة رفض الدفعة كاملة عند غياب الجلسة أو اختلاف صاحب الربط.
          const deleting=key=>ops.some(([op,k])=>op==='delete'&&key===k)
          if(deleting('term_claim/s0')){
            const path='term_sess/'+records.get('term_claim/s0').uid
            if(deleting(path)!==(records.get(path)?.sid==='s0')){
              onDenied?.()
              deny()
            }
          }
          for(const [op,key,data] of ops)
            if(op==='delete')records.delete(key)
            else records.set(key,{...records.get(key),...data})
        }
      }
    },
    async runTransaction(fn){
      const tx=fs.batch();tx.get=r=>r.get()
      const res=await fn(tx);await tx.commit();return res
    }
  }
  const firebase={firestore:{FieldValue:{serverTimestamp:()=>123}}}
  const need=async()=>{}
  const seat=eval('('+source+')')
  const check=v=>{if(!v)throw Error('مخالفة في ربط الجلسة')}
  const g='g1',sid='s0',r={g,sid}
  check(await seat('login',{g,code:'123456'})==='ok')
  const token=records.get('term_sess/device')
  check(token.k===await codeHash(g,'123456')&&!token.code)
  check(await seat('claim',r)==='ok'&&batches[0].length===2)
  check(records.get('term_sess/device').sid===sid&&records.get('term_claim/s0').uid==='device')
  check(await seat('claim',r)==='ok'&&batches.length===1)
  au.currentUser.uid='second'
  await seat('login',{g,code:'123456'})
  check(await seat('claim',r)==='taken'&&!records.get('term_sess/second').sid)
  S.staff={role:'owner'}
  check((await seat('list',{g}))[0].at===123)
  check(await seat('unlink',{...r,at:122})==='changed')
  check(await seat('unlink',{...r,at:123})==='ok')
  check(!records.has('term_sess/device')&&!records.has('term_claim/s0'))
  const orphan={uid:'device',g,at:123}
  for(const current of [null,{g,k:'existing'},{g,sid:'s6'}]){
    records.set('term_claim/s0',orphan)
    if(current)records.set('term_sess/device',current)
    const n=batches.length
    check(await seat('unlink',{...r,at:123})==='ok')
    check(!records.has('term_claim/s0')&&records.get('term_sess/device')===(current??undefined))
    check(batches.length===n+2&&batches[n+1].length===1)
  }
  records.set('term_claim/s0',orphan)
  onDenied=()=>records.set('term_claim/s0',{...orphan,at:456})
  check(await seat('unlink',{...r,at:123})==='changed')
  check(records.get('term_claim/s0').at===456&&records.get('term_sess/device').sid==='s6')
  records.delete('term_claim/s0');records.delete('term_sess/device');onDenied=null
  S.staff=null;au.currentUser.uid='device'
  check(await seat('claim',r)==='expired')
  au.currentUser.uid='second'
  check(await seat('claim',r)==='ok'&&await seat('leave',r)==='ok'&&records.size===0)
 }""",source)
 assert not errors,errors
 print('client batch, conflict, revoke, orphan x3, concurrent change, rebind, logout ok')
