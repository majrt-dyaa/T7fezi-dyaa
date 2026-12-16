'use strict'
const {onCall,HttpsError}=require('firebase-functions/v2/https')
const {initializeApp}=require('firebase-admin/app')
const {getFirestore}=require('firebase-admin/firestore')
const {createHash}=require('node:crypto')
initializeApp()
const db=getFirestore()
const owner='Ycq9SBu9zMND4sfXEfaEPEGT64q2'
const id=x=>typeof x==='string'&&x.length>0&&x.length<=128&&!x.includes('/')&&!['.','..'].includes(x)
const deny=()=>{throw new HttpsError('permission-denied','تعذر التحقق من الجلسة')}
exports.diyaSeat=onCall({region:'us-central1',maxInstances:10},async req=>{
  const uid=req.auth?.uid
  if(!uid)deny()
  const {op,g,sid,code,at}=req.data||{}
  const staff=op==='list'||op==='unlink'
  if(!id(g)||(!['login','list','leave'].includes(op)&&!id(sid)))deny()
  const session=db.doc('term_sess/'+uid)
  return db.runTransaction(async tx=>{
    const read=async ref=>(await tx.get(ref)).data()
    const rows=async()=>((await read(db.doc('term/students')))?.list||[]).filter(s=>!s.x&&s.g===g&&id(s.id))
    if(staff){
      const admin=await read(db.doc('admins/'+uid))
      const all=uid===owner||admin&&['admin','owner'].includes(admin.role||'admin')
      if(!all&&!admin)deny()
      const group=(await read(db.doc('term/groups')))?.list?.find(x=>x.id===g)
      if(!all&&!group?.sups?.includes(uid))deny()
      const roster=await rows()
      if(op==='list'){
        if(!roster.length)return []
        const docs=await tx.getAll(...roster.map(s=>db.doc('term_claim/'+s.id)))
        return docs.filter(x=>x.exists).map(x=>({sid:x.id,at:x.data().at}))
      }
      if(!roster.some(s=>s.id===sid))deny()
      const ref=db.doc('term_claim/'+sid),claim=await read(ref)
      if(!claim||claim.at!==at) return 'changed'
      const prior=db.doc('term_sess/'+claim.uid)
      if((await read(prior))?.sid===sid)tx.delete(prior)
      tx.delete(ref)
      return 'ok'
    }
    if(req.auth.token.firebase?.sign_in_provider!=='anonymous')deny()
    const current=await read(session)
    if(op==='leave'){
      if(!current)return 'ok'
      if(current.g!==g||(current.sid||null)!==(sid||null))deny()
      if(current.sid){
        const ref=db.doc('term_claim/'+current.sid),claim=await read(ref)
        if(claim?.uid===uid&&claim.g===g)tx.delete(ref)
      }
      tx.delete(session)
      return 'ok'
    }
    const secret=await read(db.doc('term_secret/'+g))
    if(op==='login'){
      if(typeof code!=='string'||!/^\d{6}$/.test(code))deny()
      const k=createHash('sha256').update('majrah-term:'+g+':'+code).digest('hex')
      if(!secret||secret.k!==k)return 'wrong'
      if(current?.sid&&current.g!==g)return 'busy'
      tx.set(session,{g,k,at:Date.now(),...(current?.sid?{sid:current.sid}:{})})
      return current?.sid?{sid:current.sid}:'ok'
    }
    if(op!=='claim'||!secret?.k||current?.g!==g||current.k!==secret.k)return 'expired'
    if(current.sid&&current.sid!==sid)return 'busy'
    if(!(await rows()).some(s=>s.id===sid))return 'moved'
    const ref=db.doc('term_claim/'+sid),prior=await read(ref)
    if(prior&&(prior.uid!==uid||prior.g!==g))return 'taken'
    if(!prior)tx.create(ref,{uid,g,at:Date.now()})
    if(!current.sid)tx.update(session,{sid})
    return 'ok'
  })
})
