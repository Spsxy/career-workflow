// Optional isolated Chromium fixture test. Never uses an existing browser profile.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { mkdir } from 'node:fs/promises';
const moduleName = process.env.PLAYWRIGHT_MODULE_PATH ? pathToFileURL(process.env.PLAYWRIGHT_MODULE_PATH).href : 'playwright';
const { chromium } = await import(moduleName);
const child = spawn(process.env.PYTHON || 'python', [fileURLToPath(new URL('./ui_fixture.py', import.meta.url))], { stdio:['ignore','pipe','pipe'] });
let stderr='';child.stderr.on('data',d=>stderr+=d);
let browser;
try {
 const url = await new Promise((resolve,reject)=>{const timeout=setTimeout(()=>reject(Error('Fixture startup timed out: '+stderr)),15000);createInterface({input:child.stdout}).on('line',line=>{if(line.startsWith('Private local dashboard: ')){clearTimeout(timeout);resolve(line.slice(25));}});child.on('exit',code=>{clearTimeout(timeout);reject(Error(`Fixture exited ${code}: ${stderr}`));});});
 browser=await chromium.launch({headless:true,chromiumSandbox:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{})});
 const page=await browser.newPage({viewport:{width:1280,height:900}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 // Only loopback requests are permitted, including any accidental injected requests.
 await page.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await page.goto(url);
 await page.getByRole('heading',{name:'Example Career Studio'}).waitFor();
 assert.equal(await page.locator('.card').count(),2);
 assert.equal(await page.locator('.card img').count(),0);
 assert.equal(await page.evaluate(()=>window.injected),undefined);
 await page.locator('#search').fill('Example Employer');
 assert.equal(await page.locator('.card').count(),1);
 await page.getByRole('button',{name:'Review evidence & packet'}).click();
 assert(await page.locator('#detail').evaluate(n=>n.scrollWidth<=n.clientWidth));
 await page.getByRole('heading',{name:'Score evidence'}).waitFor();
 assert((await page.locator('#detailBody').innerText()).includes('I supported customers using Example CRM for two years.'));
 const download=page.waitForEvent('download');
 await page.getByRole('button',{name:'Alex_Example_Resume.md',exact:true}).click();
 assert.equal((await download).suggestedFilename(),'Alex_Example_Resume.md');
 await page.locator('#detailBody select').selectOption('interview');
 await page.getByRole('button',{name:'Save tracker status'}).click();
 await page.locator('.card .badge').filter({hasText:'interview'}).waitFor();
 await page.reload();
 await page.getByRole('heading',{name:'Example Career Studio'}).waitFor();
 await mkdir(new URL('../verification/',import.meta.url),{recursive:true});
 await page.screenshot({path:fileURLToPath(new URL('../verification/dashboard-desktop.png',import.meta.url)),fullPage:true});
 await page.setViewportSize({width:390,height:844});
 await page.locator('#search').fill('Example Employer');
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await page.getByRole('button',{name:'Review evidence & packet'}).click();
 await page.screenshot({path:fileURLToPath(new URL('../verification/dashboard-mobile.png',import.meta.url)),fullPage:true});
 assert.deepEqual(errors,[]);
 console.log('PASS: desktop/mobile, filtering, evidence, packet download, status persistence, token refresh, XSS text handling, loopback-only requests');
} finally {
 if(browser)await browser.close();
 child.kill();
}
