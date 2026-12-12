/* Screenshot + browser QA. Run: node tests/screenshots.js
   Serves the build at / and /funded-case/ and captures templates. */
const {chromium}=require("/tmp/pw/node_modules/playwright-core");
const http=require("http"),fs=require("fs"),path=require("path");
const ROOT=path.join(__dirname,"..");
const MIME={".html":"text/html",".css":"text/css",".js":"text/javascript",".webp":"image/webp",".jpg":"image/jpeg",".png":"image/png"};
const server=http.createServer((req,res)=>{
 let url=decodeURIComponent(req.url.split("?")[0]);
 if(url.startsWith("/funded-case/"))url=url.slice("/funded-case".length);
 if(url==="/")url="/index.html";
 const file=path.join(ROOT,url);
 if(!file.startsWith(ROOT)||!fs.existsSync(file)||fs.statSync(file).isDirectory()){res.writeHead(404);res.end("404");return}
 res.writeHead(200,{"Content-Type":MIME[path.extname(file)]||"application/octet-stream"});
 fs.createReadStream(file).pipe(res);});
(async()=>{
 await new Promise(r=>server.listen(0,"127.0.0.1",r));
 const port=server.address().port,base=`http://127.0.0.1:${port}`;
 const exe=process.env.HOME+"/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell";
 const browser=await chromium.launch({executablePath:exe});
 const out=path.join(ROOT,"screenshots");fs.mkdirSync(out,{recursive:true});
 const errors=[];let shots=0;
 const sizes=[["1440x900",1440,900],["1920x1080",1920,1080],["768x1024",768,1024],["390x844",390,844],["360x800",360,800]];
 const templates=["index.html","firms.html","challenges.html","offers.html","firm.html?firm=ftmo","compare.html?firms=ftmo,the5ers","cases.html","tools.html","tools-drawdown.html","demo-portals.html","dashboard.html","portal-admin.html","reviews.html","payouts.html","match.html"];
 for(const [label,w,h] of sizes){
  for(const theme of ["dark","light"]){
   if(!(label==="1440x900"||label==="390x844")&&theme==="light")continue;
   const ctx=await browser.newContext({viewport:{width:w,height:h}});
   const page=await ctx.newPage();
   page.on("console",m=>{if(m.type()==="error")errors.push(label+" "+theme+" console: "+m.text())});
   page.on("pageerror",e=>errors.push(label+" "+theme+" pageerror: "+e.message));
   await page.goto(base+"/index.html",{waitUntil:"networkidle"});
   await page.evaluate(t=>{localStorage.setItem("fc2_theme",JSON.stringify(t));document.documentElement.dataset.theme=t},theme);
   await page.reload({waitUntil:"networkidle"});
   const name=`home-${label}-${theme}.png`;
   await page.screenshot({path:path.join(out,name)});shots++;
   if(label==="1440x900"&&theme==="dark"){await page.screenshot({path:path.join(out,"home-1440x900-dark-full.png"),fullPage:true});shots++}
   await ctx.close();
  }
 }
 // every template at desktop dark + mobile dark
 for(const t of templates){
  for(const [label,w,h] of [["1440x900",1440,900],["390x844",390,844]]){
   const ctx=await browser.newContext({viewport:{width:w,height:h}});
   const page=await ctx.newPage();
   page.on("console",m=>{if(m.type()==="error")errors.push(t+" "+label+" console: "+m.text())});
   page.on("pageerror",e=>errors.push(t+" "+label+" pageerror: "+e.message));
   const resp=await page.goto(base+"/funded-case/"+t,{waitUntil:"networkidle"});
   if(!resp||resp.status()!==200)errors.push(t+" "+label+" HTTP "+(resp?resp.status():"none"));
   const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1);
   if(overflow)errors.push(t+" "+label+" horizontal overflow");
   const slug=t.replace(/[^a-z0-9]+/gi,"-").replace(/^-|-$/g,"");
   await page.screenshot({path:path.join(out,`${slug}-${label}-dark.png`)});shots++;
   await ctx.close();
  }
 }
 // interaction smoke: theme toggle, tabs, filter, compare, calculator, case
 const ctx=await browser.newContext({viewport:{width:1440,height:900}});
 const page=await ctx.newPage();let smoke=0;const ok=(n,c)=>{console.log((c?"SMOKE PASS ":"SMOKE FAIL ")+n);if(c)smoke++;else errors.push("smoke: "+n)};
 await page.goto(base+"/index.html",{waitUntil:"networkidle"});
 await page.click("#theme-toggle");ok("theme toggle to light",await page.evaluate(()=>document.documentElement.dataset.theme==="light"));
 await page.click("#theme-toggle");ok("theme toggle back to dark",await page.evaluate(()=>document.documentElement.dataset.theme==="dark"));
 await page.click('[data-tab="challenges"]');ok("home tab switches + URL",page.url().includes("tab=challenges")&&await page.isVisible("#tab-challenges"));
 await page.goto(base+"/firms.html",{waitUntil:"networkidle"});
 await page.fill("#f-q","ftmo");await page.waitForTimeout(200);
 ok("directory search filters",await page.evaluate(()=>document.querySelectorAll("#directory-table tbody tr").length===1));
 await page.goto(base+"/tools-drawdown.html",{waitUntil:"networkidle"});
 await page.click('button[type="submit"]');await page.waitForTimeout(200);
 ok("calculator computes",await page.evaluate(()=>document.querySelector("#calc-out").textContent.includes("47,500")||document.querySelector("#calc-out").textContent.includes("47500")));
 await page.goto(base+"/cases.html?ref=FC-DEMO-1001",{waitUntil:"networkidle"});
 ok("case timeline renders 13 stages",await page.evaluate(()=>document.querySelectorAll("#case-track-out .timeline li").length===13));
 await page.goto(base+"/demo-portals.html",{waitUntil:"networkidle"});
 ok("5 demo portal cards",await page.evaluate(()=>document.querySelectorAll("[data-enter-portal]").length===5));
 await ctx.close();
 await browser.close();server.close();
 console.log(`\nScreenshots: ${shots}  Smoke passed: ${smoke}/7  Errors: ${errors.length}`);
 errors.forEach(e=>console.log("ERROR",e));
 process.exit(errors.length?1:0);
})().catch(e=>{console.error(e);process.exit(2)});
