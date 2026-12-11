const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const fs=require('node:fs');
const os=require('node:os');
const screenshots=fs.mkdtempSync(path.join(os.tmpdir(),'starlight-smoke-'));
const shot=name=>path.join(screenshots,name);
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-gpu','--disable-dev-shm-usage']});
 const ctx=await browser.newContext({viewport:{width:1280,height:720},offline:true});
 const errors=[],network=[];
 const page=await ctx.newPage();
 page.on('pageerror',e=>errors.push(e.message));
 page.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 await page.goto(pathToFileURL(path.resolve(__dirname,'../examples/starlight/Starlight-Signal.html')).href);
 await page.waitForFunction(()=>typeof nodes!=='undefined'&&nodes&&Object.keys(nodes).length===38);
 await page.evaluate(async()=>{for(const src of Object.values(STARLIGHT_ART)){const img=new Image();img.src=src;await img.decode();if(img.naturalWidth!==1152||img.naturalHeight!==640)throw Error('Bad asset dimensions')}});await page.waitForTimeout(650);await page.screenshot({path:shot('title.png')});
 async function click(sel){await page.locator(sel).click();}
 async function start(){await click('#newGameBtn');assert.equal(await page.evaluate(()=>current),'ss_01');}
 async function reachChoice(id){
  for(let i=0;i<30;i++){
   const cur=await page.evaluate(()=>current);
   if(cur===id){await page.keyboard.press('Enter');await page.waitForSelector('#choices button');return;}
   await page.keyboard.press('Enter');await page.keyboard.press('Enter');
  }
  throw Error('Could not reach '+id);
 }
 async function ending(expected){
  for(let i=0;i<30;i++){if(await page.locator('#endingCard').isVisible()){assert.equal(await page.locator('#endingTitle').textContent(),expected);return;}await page.keyboard.press('Enter');await page.keyboard.press('Enter');}
  throw Error('No ending');
 }
 let routes=0;
 for(const a of [0,1])for(const b of [0,1])for(const c of [0,1,2]){
  if(await page.locator('#endingCard').isVisible())await click('#endingTitleBtn');
  await start();await reachChoice('ss_08');
  if(routes===0){await page.waitForTimeout(650);await page.screenshot({path:shot('choice.png')});}
  await page.locator('#choices button').nth(a).click();
  await reachChoice('ss_10');await page.locator('#choices button').nth(b).click();
  await reachChoice('ss_15');await page.locator('#choices button').nth(c).click();
  await ending(c===2?'The Last Train':c===1||(a===1&&b===1)?'Open Signal':'Starlight Signal');
  routes++;
 }
 await click('#endingTitleBtn');await click('#endingsBtn');
 assert.equal(await page.locator('.endingTile.done').count(),3);
 await click('#modalClose');await start();await reachChoice('ss_08');
 await page.locator('#choices button').nth(0).click();assert.equal(await page.evaluate(()=>vars.trust),1);
 await click('#rollbackBtn');assert.equal(await page.evaluate(()=>current),'ss_08');assert.equal(await page.evaluate(()=>vars.trust),0);
 await page.keyboard.press('Enter');await page.waitForSelector('#choices button');
 await page.locator('#choices button').nth(1).click();
 await click('#saveBtn');await page.locator('.slotAction').first().click();
 const saved=await page.evaluate(()=>current);
 await page.reload();await page.waitForFunction(()=>nodes!==null);
 await click('#continueBtn');assert.equal(await page.evaluate(()=>current),saved);
 await click('#loadBtn');await page.locator('.slotAction').first().click();assert.equal(await page.evaluate(()=>current),saved);
 await click('#historyBtn');assert.ok(await page.locator('.historyItem').count()>0);await click('#modalClose');
 await click('#titleBtn');await click('#galleryBtn');assert.ok(await page.locator('.galleryItem img').count()>=3);await click('#modalClose');
 await click('#settingsBtnTitle');assert.equal(await page.locator('#modalTitle').textContent(),'Settings');await click('#modalClose');
 await page.setViewportSize({width:390,height:844});await page.waitForTimeout(650);await page.screenshot({path:shot('mobile-title.png')});await start();await reachChoice('ss_08');await page.waitForTimeout(650);await page.screenshot({path:shot('mobile-choice.png')});
 const choiceBoxes=await page.locator('#choices button').evaluateAll(els=>els.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.right,r.bottom]}));
 assert.ok(choiceBoxes.every(r=>r[0]>=0&&r[1]>=0&&r[2]<=390&&r[3]<=844));
 assert.deepEqual(errors,[]);assert.deepEqual(network,[]);
 console.log(JSON.stringify({screenshots,routes,unlocked:3,rollback:'pass',saveLoad:'pass',history:'pass',gallery:'pass',mobile:'pass',network,errors}));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
