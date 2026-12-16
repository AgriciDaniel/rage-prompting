const { chromium } = require('playwright-core')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const path = require('node:path')
;(async()=>{
 const browser = await chromium.launch({executablePath:process.env.CHROMIUM_PATH})
 try {
  for(const width of [320, 375, 741, 960, 1120, 1280]){
   const p = await browser.newPage({viewport:{width,height:900}})
   const errors=[]
   p.on('pageerror',e=>errors.push(e.message))
   p.on('request',req=>{if(!req.url().startsWith('file:'))errors.push('network request')})
   await p.goto(pathToFileURL(path.resolve(__dirname,'../demo.html')).href)
   await p.emulateMedia({reducedMotion:width===320?"reduce":"no-preference"})
   assert(await p.evaluate(()=>getComputedStyle(document.querySelector('#mascot')).transform.startsWith('matrix(-1,')))
   assert(await p.evaluate(async()=>{
    const sprite=new Image()
    sprite.src='assets/reactions.png'
    await sprite.decode()
    return sprite.naturalWidth===4*sprite.naturalHeight
   }))
   const examples=new Set()
   for(const button of await p.locator("[data-demo]").all()){
    await button.click()
    examples.add(await p.inputValue("#rant"))
    assert(await p.isEnabled("#copyPacket"))
   }
   assert.equal(examples.size,3)
   await p.click("#clear")
   assert.equal(await p.inputValue("#packet"),"")
   for(const sequence of [[1,2,3],[1,1,2]]){
    for(const [index,n] of sequence.entries()){
     await p.click('#claim')
     assert.equal(await p.locator('i').count(),n)
     assert.equal(await p.locator('#actor').evaluate(a=>a.classList.contains('hot')),index>0 && sequence[1]===2)
     assert.deepEqual(await p.locator('#track strong').allTextContents(),sequence.map((v,i)=>i<=index?String(v):'?'))
     if(width===320)assert.equal(await p.evaluate(()=>document.getAnimations().length),0)
     await p.evaluate(()=>document.getAnimations().forEach(a=>a.finish()))
     assert(await p.evaluate(()=>{
      const q=document.querySelector('#quip').getBoundingClientRect()
      const h=document.querySelector('h1').getBoundingClientRect()
      return q.left>=0 && q.right<=innerWidth && (q.left>=h.right || q.top>=h.bottom)
     }), 'Reaction overlaps title at '+width)
    }
    await p.click('#swap')
   }
   await p.focus('#claim')
   await p.keyboard.press('Enter')
   assert.equal(await p.locator('i').count(),1)
   await p.click('#reset')
   assert.equal(await p.locator('i').count(),0)
   assert(await p.isDisabled('#copyPacket'))
   const rant='Keep calls. <img src=x> "Wait"\nMute resets.'
   await p.fill('#rant',rant)
   await p.selectOption('#tone','Quiet')
   await p.check('#clip')
   const prompt=await p.inputValue('#packet')
   assert.deepEqual(JSON.parse(prompt.trim().split('\n').pop()),{delivery:'Quiet',clipMode:true,rant})
   assert(prompt.includes('Video Breakdown') && prompt.includes('First decision'))
   await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:async s=>{window.lastCopy=s}}}))
   await p.click('#copyPacket')
   assert.equal(await p.evaluate(()=>window.lastCopy),prompt)
   await p.evaluate(()=>{navigator.clipboard.writeText=async()=>{throw Error('blocked')}})
   await p.click('#copyPacket')
   assert(await p.evaluate(()=>document.activeElement.id==='packet' && packet.selectionEnd===packet.value.length))
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
   await p.fill('#rant','   ')
   assert.equal(await p.inputValue('#packet'),'')
   assert(await p.isDisabled('#copyPacket'))
   assert.deepEqual(errors,[])
   console.log(width,'PASS: 123 / 112, reset, input, context, clipboard mock and fallback, layout, no network')
   await p.close()
  }
 } finally { await browser.close() }
})()
