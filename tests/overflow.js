const {chromium}=require('/tmp/pw/node_modules/playwright-core');
const http=require('http'),fs=require('fs'),path=require('path');
const root='/home/hatch/workspace/funded-case-v2';
const mime={'.html':'text/html','.css':'text/css','.js':'text/javascript','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.ico':'image/x-icon','.txt':'text/plain','.json':'application/json'};
const srv=http.createServer((req,res)=>{let p=decodeURIComponent(req.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(root,p);fs.readFile(f,(e,d)=>{if(e){res.writeHead(404);res.end()}else{res.writeHead(200,{'Content-Type':mime[path.extname(f)]||'application/octet-stream'});res.end(d)}})});
(async()=>{await new Promise(r=>srv.listen(0,r));const port=srv.address().port;
const browser=await chromium.launch({executablePath:process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell'});
const widths=[320,344,360,375,390,393,414,430,480,600,768,820,1024,1280,1366,1440,1536,1920,2560];
const pages=['index.html','firms.html','challenges.html','cases.html','tools.html','demo-portals.html','portal-admin.html','firm.html?firm=ftmo'];
let bad=0;
for(const pg of pages){for(const w of widths){
 const ctx=await browser.newContext({viewport:{width:w,height:844},deviceScaleFactor:w<500?2:1});
 const page=await ctx.newPage();const errs=[];page.on('pageerror',e=>errs.push(e.message));
 await page.goto(`http://127.0.0.1:${port}/${pg}`,{waitUntil:'networkidle'}).catch(()=>{});
 const r=await page.evaluate(()=>{const vw=document.documentElement.clientWidth;const sw=document.documentElement.scrollWidth;
   const off=[];document.querySelectorAll('*').forEach(el=>{const b=el.getBoundingClientRect();if(b.right>vw+1&&b.width>0&&off.length<4)off.push(el.tagName+'.'+(el.className&&el.className.baseVal!==undefined?'':String(el.className).split(' ')[0])+' right='+Math.round(b.right))});
   return{vw,sw,off}});
 if(r.sw>r.vw+1||errs.length){bad++;console.log('OVERFLOW',pg,w,'scrollWidth',r.sw,'viewport',r.vw,r.off.join(' | '),errs.join(';'))}
 await ctx.close();
}}
console.log(bad?`FAIL ${bad} overflow/error combos`:`PASS no horizontal overflow: ${pages.length} pages x ${widths.length} widths`);
await browser.close();srv.close();process.exit(bad?1:0)})();
