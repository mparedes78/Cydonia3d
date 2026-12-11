const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:800,height:650},acceptDownloads:true});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('file://'+path.resolve(__dirname,'../../visor_layers.html'));
 await page.waitForFunction(()=>document.getElementById('status').textContent.includes('triangles'));
 assert.equal(await page.evaluate(()=>layers.length),2);
 assert.equal(await page.evaluate(()=>offsetKm(layers[1])),.5);
 const sample=await page.evaluate(()=>[heights[0],heights[1000],heights.length]);
 await page.locator('#shadow').uncheck();
 await page.locator('#manual').check();
 await page.locator('#layers input[data-field=visible]').first().uncheck();
 assert.equal(await page.evaluate(()=>layers[0].visible),false);
 await page.locator('#layers input[data-field=opacity]').last().fill('45');
 assert.equal(await page.evaluate(()=>layers[1].opacity),45);
 await page.locator('#exploded').uncheck();
 assert.equal(await page.evaluate(()=>offsetKm(layers[1])),0);
 await page.locator('#resetLayers').click();
 assert.equal(await page.evaluate(()=>offsetKm(layers[1])),.5);
 await page.locator('#layers button[data-move="1"]').first().click();
 assert.equal(await page.evaluate(()=>layers[0].id),'relief');
 await page.locator('#separation').fill('750');await page.locator('#separation').press('Tab');
 assert.equal(await page.evaluate(()=>offsetKm(layers[1])),.75);
 assert.deepEqual(await page.evaluate(()=>[heights[0],heights[1000],heights.length]),sample);
 await page.locator('#fly').click();assert.equal(await page.evaluate(()=>fly),true);
 await page.locator('#play').click();await page.waitForTimeout(200);await page.locator('#pause').click();
 assert.equal(await page.evaluate(()=>playing),false);
 assert.deepEqual(errors,[]);
 console.log('PASS: WebGL initialization, controls, shared terrain, offsets, solar playback, flight; no page errors');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
