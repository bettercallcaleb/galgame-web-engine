const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const fs=require('node:fs');
const os=require('node:os');
const screenshots=fs.mkdtempSync(path.join(os.tmpdir(),'starlight-v2-'));
const shot=name=>path.join(screenshots,name);
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-gpu','--disable-dev-shm-usage']});
 try{
 const ctx=await browser.newContext({viewport:{width:1280,height:720},offline:true});
 const page=await ctx.newPage(),errors=[],network=[];
 page.on('pageerror',e=>errors.push(e.message));
 page.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 await page.goto(pathToFileURL(path.resolve(__dirname,'../examples/starlight/Starlight-Signal.html')).href);
 await page.waitForFunction(()=>typeof nodes!=='undefined'&&nodes&&Object.keys(nodes).length===168);
 await page.evaluate(async()=>{for(const src of Object.values(STARLIGHT_ART)){const img=new Image();img.src=src;await img.decode();if(img.naturalWidth!==1152||img.naturalHeight!==640)throw Error('Bad asset dimensions')}});
 await page.waitForTimeout(650);await page.screenshot({path:shot('title.png')});
 const cases=[];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++)for(let d=0;d<3;d++)for(let e=0;e<2;e++)for(let f=0;f<2;f++){
  const expected=e===0?['A Sky We Share','The Next Table','An Unwritten Chapter'][d]:b===0&&c===0&&f===0?'The Lanterns of Bellweather':'The Last Train Home';
  cases.push({p:[a,b,c,d,e,f],expected});
 }
 const reached=new Set(),endings={};
 for(const {p,expected} of cases){
  const result=await page.evaluate(p=>{
   if(gameScreen.classList.contains('active'))showTitle();
   $('newGameBtn').click();
   let idx=0,steps=0,visited=[];
   while(!nodes[current]||nodes[current].type!=='ending'){
    if(++steps>180)throw Error('Unexpected loop at '+current);
    const node=nodes[current];if(!node)throw Error('Missing current node');
    visited.push(current);
    if(typing)finishTyping();
    if(node.choice){
     if(choices.children.length!==node.choice.length)throw Error('Missing options '+current);
     choices.children[p[idx++]].click();
    }else advance();
   }
   visited.push(current);
   return {title:endingTitle.textContent,idx,visited,unlock:unlocks.endings.length,visible:!endingCard.classList.contains('hidden')};
  },p);
  assert.equal(result.title,expected,JSON.stringify(p));
  assert.equal(result.idx,6);assert.equal(result.visible,true);
  result.visited.forEach(x=>reached.add(x));endings[result.title]=(endings[result.title]||0)+1;
 }
 await page.locator('#endingReplayBtn').click();assert.equal(await page.evaluate(()=>current),'v2_final_choice');await page.keyboard.press('Enter');await page.locator('#choices button').nth(0).click();
 await page.evaluate(()=>{while(nodes[current].type!=='ending'){if(typing)finishTyping();advance()}});
 await page.locator('#endingTitleBtn').click();await page.locator('#endingsBtn').click();
 assert.equal(await page.locator('.endingTile.done').count(),5);
 await page.locator('#modalClose').click();await page.locator('#charactersBtn').click();
 assert.equal(await page.locator('.profileCard').count(),4);
 await page.waitForTimeout(500);await page.screenshot({path:shot('cast.png')});
 assert.ok(await page.locator('.profileCard').last().isVisible());
 const castFit=await page.locator('.profileGrid').evaluate(e=>e.scrollHeight<=e.clientHeight+2);assert.equal(castFit,true);
 await page.locator('#modalClose').click();
 async function start(){await page.locator('#newGameBtn').click();assert.equal(await page.evaluate(()=>current),'v2_open_01');}
 async function reach(target,decisions=[]){
  await page.evaluate(({target,decisions})=>{
   let idx=0;
   for(let i=0;i<180;i++){
    if(current===target){if(typing)finishTyping();return;}
    const node=nodes[current];if(!node||node.type==='ending')throw Error('Target not reached: '+target);
    if(typing)finishTyping();
    if(node.choice){const choice=decisions[idx++];if(choice===undefined)throw Error('Missing decision '+current);choices.children[choice].click();}
    else advance();
   }
   throw Error('Timeout reaching '+target);
  },{target,decisions});
 }
 await start();
 await page.keyboard.press('Enter');await page.keyboard.press('Enter');
 assert.equal(await page.evaluate(()=>current),'v2_open_02');
 await reach('v2_open_09');await page.waitForTimeout(650);await page.screenshot({path:shot('elena.png')});
 await reach('v2_open_13');await page.waitForTimeout(650);await page.screenshot({path:shot('iris.png')});
 await reach('v2_first');await page.waitForTimeout(650);await page.screenshot({path:shot('choice.png')});
 await page.locator('#choices button').nth(1).click();await reach('v2_cafe_decision');
 await page.waitForTimeout(650);await page.screenshot({path:shot('maya.png')});
 await page.locator('#choices button').nth(0).click();
 assert.equal(await page.evaluate(()=>vars.evidence),1);
 await page.locator('#rollbackBtn').click();
 assert.equal(await page.evaluate(()=>current),'v2_cafe_decision');
 assert.equal(await page.evaluate(()=>vars.evidence||0),0);
 await page.keyboard.press('Enter');await page.locator('#choices button').nth(0).click();
 await reach('v2_route',[0]);await page.waitForTimeout(1300);await page.screenshot({path:shot('routes.png')});
 await page.locator('#choices button').nth(2).click();
 await page.locator('#saveBtn').click();await page.locator('.slotAction').first().click();
 const saved=await page.evaluate(()=>({current,evidence:vars.evidence}));
 await page.reload();await page.waitForFunction(()=>nodes!==null);await page.locator('#continueBtn').click();
 assert.deepEqual(await page.evaluate(()=>({current,evidence:vars.evidence})),saved);
 await page.locator('#loadBtn').click();await page.locator('.slotAction').first().click();
 assert.deepEqual(await page.evaluate(()=>({current,evidence:vars.evidence})),saved);
 await page.locator('#historyBtn').click();assert.ok(await page.locator('.historyItem').count()>0);await page.locator('#modalClose').click();
 await page.locator('#titleBtn').click();await page.locator('#galleryBtn').click();
 assert.equal(await page.locator('.galleryItem img').count(),14);await page.locator('#modalClose').click();
 await page.locator('#settingsBtnTitle').click();assert.equal(await page.locator('#modalTitle').textContent(),'Settings');await page.locator('#modalClose').click();
 await page.setViewportSize({width:390,height:844});await page.waitForTimeout(650);await page.screenshot({path:shot('mobile-title.png')});
 await start();await reach('v2_route',[1,0,0]);await page.waitForTimeout(650);await page.screenshot({path:shot('mobile-choice.png')});
 const boxes=await page.locator('#choices button').evaluateAll(els=>els.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.right,r.bottom]}));
 assert.equal(boxes.length,3);assert.ok(boxes.every(r=>r[0]>=0&&r[1]>=0&&r[2]<=390&&r[3]<=844));
 assert.deepEqual(errors,[]);assert.deepEqual(network,[]);
 console.log(JSON.stringify({screenshots,paths:cases.length,endings,visibleNodes:reached.size,rollback:'pass',saveLoad:'pass',history:'pass',cast:'pass',gallery:'pass',mobile:'pass',network,errors}));
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
