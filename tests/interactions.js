/* Funded Case V2.1 interaction suite. Run: node tests/interactions.js
   Serves the build locally, drives headless Chromium (playwright-core in
   /tmp/pw). Named pass/fail checks; exit 1 if any check fails.
   Console/page errors are collected per page and fail that page's check. */
const {chromium}=require("/tmp/pw/node_modules/playwright-core");
const http=require("http"),fs=require("fs"),path=require("path");
const ROOT=path.join(__dirname,"..");
const MIME={".html":"text/html",".css":"text/css",".js":"text/javascript",".webp":"image/webp",".jpg":"image/jpeg",".png":"image/png",".svg":"image/svg+xml"};
const server=http.createServer((req,res)=>{
 let url=decodeURIComponent(req.url.split("?")[0]);
 if(url==="/")url="/index.html";
 const file=path.join(ROOT,url);
 if(!file.startsWith(ROOT)||!fs.existsSync(file)||fs.statSync(file).isDirectory()){res.writeHead(404);res.end("404");return}
 res.writeHead(200,{"Content-Type":MIME[path.extname(file)]||"application/octet-stream"});
 fs.createReadStream(file).pipe(res);});

let pass=0,fail=0;const failures=[];
function check(name,cond,detail){
 if(cond){pass++;console.log("PASS "+name)}
 else{fail++;failures.push(name+(detail?" — "+detail:""));console.log("FAIL "+name+(detail?" — "+detail:""))}}
function section(s){console.log("\n== "+s)}
async function group(name,fn){try{await fn()}catch(e){check(name+" (group completed without exception)",false,String(e.message||e).split("\n")[0])}}

/* per-page console/pageerror registry: pathname -> [messages] */
const pageErrors=new Map();
function noteError(page,msg){
 let key="unknown";try{key=new URL(page.url()).pathname}catch(e){}
 if(!pageErrors.has(key))pageErrors.set(key,[]);
 pageErrors.get(key).push(msg);}

let browser,base;
async function freshPage(w=1440,h=900){
 const ctx=await browser.newContext({viewport:{width:w,height:h},permissions:["clipboard-read","clipboard-write"]});
 const page=await ctx.newPage();page.setDefaultTimeout(6000);
 page.on("console",m=>{if(m.type()==="error")noteError(page,"console: "+m.text())});
 page.on("pageerror",e=>noteError(page,"pageerror: "+e.message));
 page.on("requestfailed",r=>noteError(page,"requestfailed: "+r.url()+" "+(r.failure()||{}).errorText));
 return{ctx,page};}
async function goto(page,url){
 const resp=await page.goto(base+"/"+url,{waitUntil:"networkidle"});
 return resp;}
const ev=(page,fn,arg)=>page.evaluate(fn,arg);
const storeGet=(page,k)=>ev(page,key=>{try{return JSON.parse(localStorage.getItem("fc2_"+key))}catch(e){return null}},k);

(async()=>{
 await new Promise(r=>server.listen(0,"127.0.0.1",r));
 base=`http://127.0.0.1:${server.address().port}`;
 const exe=process.env.HOME+"/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell";
 browser=await chromium.launch({executablePath:exe});

 /* ---------- major pages load 200 ---------- */
 section("Major pages load");
 await group("major pages",async()=>{
  const {ctx,page}=await freshPage();
  const pages=["index.html","firms.html","challenges.html","offers.html","compare.html","firm.html?firm=ftmo",
   "challenge.html","cases.html","tools.html","tools-drawdown.html","tools-journal.html","tools-payout-tracker.html",
   "demo-portals.html","dashboard.html","portal-admin.html","portal-firm.html","portal-support.html","portal-super-admin.html",
   "reviews.html","payouts.html","match.html","forex.html","futures.html","crypto.html","perpetuals.html",
   "favourites.html","rankings.html","rules.html","spreads.html","calendar.html","insights.html","guides.html",
   "faq.html","about.html","contact.html","legal/privacy.html","legal/terms.html"];
  for(const p of pages){
   const resp=await goto(page,p);
   check("load 200: "+p,!!resp&&resp.status()===200,"HTTP "+(resp?resp.status():"none"));}
  await ctx.close();});

 /* ---------- navigation, mega menu, search, tabs, theme, keyboard ---------- */
 section("Navigation / mega menu / search / tabs / theme / keyboard");
 await group("nav",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"index.html");
  check("mega menu closed initially",await ev(page,()=>!document.querySelector("#mega").classList.contains("open")));
  await page.click("#menu-btn");
  check("mega menu opens + aria-expanded",await ev(page,()=>document.querySelector("#mega").classList.contains("open")&&document.querySelector("#menu-btn").getAttribute("aria-expanded")==="true"),
   "real click on #menu-btn (SVG icon) self-closes: document click handler checks e.target!==btn, icon is the target");
  check("mega menu has discover/tool/support links",await ev(page,()=>{const h=[...document.querySelectorAll("#mega a")].map(a=>a.getAttribute("href"));return["firms.html","challenges.html","tools.html","cases.html","demo-portals.html"].every(x=>h.includes(x))}));
  await page.keyboard.press("Escape");
  check("Escape closes mega menu",await ev(page,()=>!document.querySelector("#mega").classList.contains("open")&&document.querySelector("#menu-btn").getAttribute("aria-expanded")==="false"));
  for(const m of["forex.html","futures.html","crypto.html","perpetuals.html"])
   check("market link present: "+m,await ev(page,href=>!!document.querySelector('a[href="'+href+'"]'),m));
  await page.click('header a[href="futures.html"]');
  await page.waitForLoadState("networkidle");
  check("market link navigates + hub filter preset (Futures)",page.url().includes("futures.html")&&await ev(page,()=>document.querySelector("#f-market").value==="Futures"));
  await goto(page,"index.html");
  /* global search */
  await page.fill("#global-search","ftmo");await page.waitForTimeout(200);
  check("global search shows FTMO firm result",await ev(page,()=>{const b=document.querySelector("#search-results");return b.classList.contains("open")&&!!b.querySelector('a[href="firm.html?firm=ftmo"]')}));
  await page.fill("#global-search","drawdown");await page.waitForTimeout(200);
  check("global search shows tool result",await ev(page,()=>!!document.querySelector('#search-results a[href="tools-drawdown.html"]')));
  await page.fill("#global-search","zzzzqq");await page.waitForTimeout(200);
  check("global search empty state",await ev(page,()=>document.querySelector("#search-results").textContent.includes("No matches")));
  await page.fill("#global-search","f");await page.waitForTimeout(200);
  check("global search closes under 2 chars",await ev(page,()=>!document.querySelector("#search-results").classList.contains("open")));
  /* home tabs */
  for(const t of["challenges","offers","reviews","firms"]){
   await page.click('[data-tab="'+t+'"]');await page.waitForTimeout(100);
   check("home tab switches: "+t,await ev(page,tab=>!document.querySelector("#tab-"+tab).hidden,t)&&page.url().includes("tab="+t));}
  await goto(page,"index.html?tab=offers");
  check("home tab from URL param",await ev(page,()=>!document.querySelector("#tab-offers").hidden));
  /* theme persists */
  const before=await ev(page,()=>document.documentElement.dataset.theme);
  await page.click("#theme-toggle");
  const after=await ev(page,()=>document.documentElement.dataset.theme);
  check("theme toggle flips",before!==after,before+" -> "+after);
  await page.reload({waitUntil:"networkidle"});
  check("theme persists after reload",await ev(page,t=>document.documentElement.dataset.theme===t,after));
  /* keyboard / aria */
  await goto(page,"index.html");
  await page.keyboard.press("Tab");await page.waitForTimeout(100);
  check("Tab focus lands on element with visible outline",await ev(page,()=>{const e=document.activeElement;if(!e||e===document.body)return false;const cs=getComputedStyle(e);return cs.outlineStyle!=="none"&&parseFloat(cs.outlineWidth)>0}));
  check("icon buttons have aria-labels",await ev(page,()=>[...document.querySelectorAll(".icon-btn")].every(b=>(b.getAttribute("aria-label")||"").trim().length>0)),
   await ev(page,()=>[...document.querySelectorAll(".icon-btn")].filter(b=>!(b.getAttribute("aria-label")||"").trim()).map(b=>b.id).join(",")));
  check("menu button aria-controls mega",await ev(page,()=>document.querySelector("#menu-btn").getAttribute("aria-controls")==="mega"));
  await ctx.close();});

 /* ---------- directory ---------- */
 section("Directory filters / sort / load-more / reset / empty");
 await group("directory",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"firms.html");
  const total=await ev(page,()=>document.querySelectorAll("#directory-table tbody tr").length);
  const firmTotal=await ev(page,()=>{const m=document.querySelector("#f-count").textContent.match(/(\d+) of (\d+)/);return m?parseInt(m[2],10):0});
  check("directory lists firms",total>0&&total===Math.min(10,firmTotal),total+" rows of "+firmTotal);
  check("directory count text",await ev(page,()=>/\d+ of \d+ firms shown/.test(document.querySelector("#f-count").textContent)));
  check("directory load-more visibility matches firm count",await ev(page,y=>document.querySelector("#f-more").hidden===(y<=10),firmTotal),"firms="+firmTotal);
  if(firmTotal>10){await page.click("#f-more");await page.waitForTimeout(200);
   check("directory load-more adds rows (real directory)",await ev(page,t=>document.querySelectorAll("#directory-table tbody tr").length>t,total));
   await page.click("#f-reset");await page.waitForTimeout(200);}
  await page.fill("#f-q","ftmo");await page.waitForTimeout(200);
  check("directory search filters to FTMO",await ev(page,()=>document.querySelectorAll("#directory-table tbody tr").length===1&&document.querySelector("#directory-table").textContent.includes("FTMO")));
  check("directory search reflected in URL",page.url().includes("q=ftmo"),page.url());
  await page.fill("#f-q","zzzzqq");await page.waitForTimeout(200);
  check("directory empty state",await ev(page,()=>document.querySelector("#directory-table").textContent.includes("No firms match")));
  await page.click("#f-reset");await page.waitForTimeout(200);
  check("directory reset restores rows + clears inputs",await ev(page,t=>document.querySelectorAll("#directory-table tbody tr").length===t&&document.querySelector("#f-q").value==="",total));
  const marketCounts={};
  for(const mkt of["Forex/CFD","Futures","Crypto","Perpetuals"]){
   await page.selectOption("#f-market",mkt);await page.waitForTimeout(200);
   marketCounts[mkt]=await ev(page,()=>{const m=document.querySelector("#f-count").textContent.match(/(\d+) of/);return m?parseInt(m[1],10):-1});}
  check("directory market filter narrows for at least one market, never exceeds total",
   Object.values(marketCounts).every(c=>c>=0&&c<=firmTotal)&&Object.values(marketCounts).some(c=>c<firmTotal),
   JSON.stringify(marketCounts)+" of "+firmTotal);
  check("directory market filter reflected in URL",page.url().includes("market="),page.url());
  await page.click("#f-reset");await page.waitForTimeout(150);
  await page.selectOption("#f-sort","az");await page.waitForTimeout(200);
  check("directory sort A-Z",await ev(page,()=>{const n=[...document.querySelectorAll("#directory-table tbody tr td:first-child")].map(td=>td.textContent.trim());const s=[...n].sort((a,b)=>a.localeCompare(b));return JSON.stringify(n)===JSON.stringify(s)}));
  /* load-more on fixture dataset (30 firms, page size 10) */
  await goto(page,"firms.html?demo=fixtures");
  check("fixture directory first page 10 + load-more visible",await ev(page,()=>document.querySelectorAll("#directory-table tbody tr").length===10&&!document.querySelector("#f-more").hidden));
  await page.click("#f-more");await page.waitForTimeout(200);
  check("directory load-more adds rows",await ev(page,()=>document.querySelectorAll("#directory-table tbody tr").length===20));
  await page.click("#f-more");await page.waitForTimeout(200);
  check("directory load-more exhausts + hides button",await ev(page,()=>document.querySelectorAll("#directory-table tbody tr").length===30&&document.querySelector("#f-more").hidden));
  /* market hub presets */
  for(const[hub,market]of[["forex.html","Forex/CFD"],["crypto.html","Crypto"],["perpetuals.html","Perpetuals"]]){
   await goto(page,hub);
   check("market hub preset: "+hub,await ev(page,m=>document.querySelector("#f-market").value===m,market));}
  await ctx.close();});

 /* ---------- firm profile, favourites, compare ---------- */
 section("Firm profile / favourite / compare tray + page / max-4 guard");
 await group("firm+compare",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"firm.html?firm=ftmo");
  check("firm profile loads FTMO",await ev(page,()=>document.querySelector("#profile h1")&&document.querySelector("#profile h1").textContent.includes("FTMO")));
  check("firm profile sections present",await ev(page,()=>["sec-0","sec-2","sec-3","sec-6"].every(id=>!!document.getElementById(id))));
  await goto(page,"firm.html?firm=no-such-firm");
  check("unknown firm shows not-found",await ev(page,()=>document.querySelector("#profile").textContent.includes("Firm not found")));
  await goto(page,"firm.html?firm=ftmo");
  await page.click('[data-fav="ftmo"]');await page.waitForTimeout(150);
  check("favourite save toggles label + persists",await ev(page,()=>document.querySelector('[data-fav="ftmo"]').textContent==="Saved")&&(await storeGet(page,"favs")||[]).includes("ftmo"));
  await goto(page,"favourites.html");
  check("favourites page lists saved firm",await ev(page,()=>document.querySelector("#fav-table").textContent.includes("FTMO")));
  /* compare add/remove + tray on directory */
  await goto(page,"firms.html");
  const slugs=await ev(page,()=>[...new Set([...document.querySelectorAll("#directory-table [data-compare]")].map(b=>b.dataset.compare))]);
  await page.click('#directory-table [data-compare="'+slugs[0]+'"]:visible');await page.waitForTimeout(150);
  check("compare add shows tray",await ev(page,()=>{const t=document.querySelector("#tray");return t&&t.classList.contains("open")&&t.textContent.includes("Compare (1/4)")}));
  await page.click('#directory-table [data-compare="'+slugs[1]+'"]:visible');await page.waitForTimeout(150);
  check("compare tray counts 2 + Compare-now link carries firms",await ev(page,s=>{const a=document.querySelector("#tray a");return a&&a.getAttribute("href").includes("firms=")&&decodeURIComponent(a.getAttribute("href")).includes(s[0])&&decodeURIComponent(a.getAttribute("href")).includes(s[1])},slugs));
  await page.click('#directory-table [data-compare="'+slugs[1]+'"]:visible');await page.waitForTimeout(150);
  check("compare remove via uncheck updates tray",await ev(page,()=>document.querySelector("#tray").textContent.includes("Compare (1/4)")));
  /* max 4 guard */
  for(const s of slugs.slice(1,4)){await page.click('#directory-table [data-compare="'+s+'"]:visible');await page.waitForTimeout(120)}
  check("compare holds 4",await ev(page,()=>document.querySelector("#tray").textContent.includes("Compare (4/4)")));
  await page.click('#directory-table [data-compare="'+slugs[4]+'"]:visible');await page.waitForTimeout(200);
  check("compare max-4 guard rejects 5th + toast",await ev(page,s=>!document.querySelector('#directory-table [data-compare="'+s+'"]').checked&&document.querySelector("#tray").textContent.includes("Compare (4/4)")&&(document.querySelector("#toast")||{}).textContent.includes("up to 4"),slugs[4]));
  /* compare page */
  await page.click("#tray a");await page.waitForLoadState("networkidle");
  check("compare page renders table for selected firms",await ev(page,()=>document.querySelectorAll("#compare-out table tbody tr").length>3&&document.querySelectorAll("[data-remove]").length===4));
  await page.click("[data-remove]");await page.waitForTimeout(200);
  check("compare page remove drops a firm",await ev(page,()=>document.querySelectorAll("[data-remove]").length===3));
  await page.selectOption("#cmp-add",slugs[4]);await page.waitForTimeout(200);
  check("compare page add firm via picker",await ev(page,()=>document.querySelectorAll("[data-remove]").length===4));
  await page.check("#cmp-diff");await page.waitForTimeout(150);
  check("compare differences-only hides identical rows",await ev(page,()=>[...document.querySelectorAll("#compare-out tr[data-same='true']")].every(tr=>tr.style.display==="none")));
  await goto(page,"compare.html");
  await page.click("#tray-clear").catch(()=>{});
  await page.waitForTimeout(150);
  check("compare tray clear empties selection",await ev(page,()=>{const t=document.querySelector("#tray");return !t||!t.classList.contains("open")}));
  await ctx.close();});

 /* ---------- challenges ---------- */
 section("Challenges filters / sort / drawer / detail");
 await group("challenges",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"challenges.html");
  check("challenges list plans",await ev(page,()=>document.querySelectorAll("#challenge-table tbody tr").length===15));
  check("challenges count text",await ev(page,()=>/\d+ (fictional|researched) plans match/.test(document.querySelector("#c-count").textContent)));
  const planTotal=await ev(page,()=>parseInt(document.querySelector("#c-count").textContent,10));
  await page.click("#c-more");await page.waitForTimeout(200);
  check("challenges load-more adds rows",await ev(page,()=>document.querySelectorAll("#challenge-table tbody tr").length===30));
  await page.selectOption("#c-market","Futures");await page.waitForTimeout(200);
  const fut=await ev(page,()=>({rows:document.querySelectorAll("#challenge-table tbody tr").length,count:document.querySelector("#c-count").textContent}));
  check("challenges market filter narrows",fut.rows>0&&parseInt(fut.count,10)<planTotal,JSON.stringify(fut));
  await page.click("#c-reset");await page.waitForTimeout(200);
  await page.selectOption("#c-steps","0");await page.waitForTimeout(200);
  check("challenges steps filter (instant)",await ev(page,()=>[...document.querySelectorAll("#challenge-table tbody tr")].every(tr=>tr.textContent.includes("Instant"))));
  await page.click("#c-reset");await page.waitForTimeout(150);
  await page.fill("#c-maxfee","100");await page.waitForTimeout(250);
  check("challenges max-fee filter",await ev(page,t=>parseInt(document.querySelector("#c-count").textContent,10)<t,planTotal));
  await page.click("#c-reset");await page.waitForTimeout(150);
  await page.fill("#c-minsize","200000");await page.waitForTimeout(250);
  check("challenges min-size filter",await ev(page,t=>parseInt(document.querySelector("#c-count").textContent,10)<t,planTotal));
  await page.click("#c-reset");await page.waitForTimeout(150);
  await page.fill("#c-q","zzzzqq");await page.waitForTimeout(250);
  check("challenges empty state",await ev(page,()=>document.querySelector("#challenge-table").textContent.includes("No plans match")));
  await page.click("#c-reset");await page.waitForTimeout(200);
  check("challenges reset restores",await ev(page,()=>document.querySelectorAll("#challenge-table tbody tr").length===15&&document.querySelector("#c-q").value===""));
  await page.selectOption("#c-sort","fee-asc");await page.waitForTimeout(250);
  const feeSort=await ev(page,()=>{const fees=[...document.querySelectorAll("#challenge-table tbody tr")].map(tr=>{const cell=tr.cells[9]?tr.cells[9].textContent:"";const m=cell.match(/\$([\d,]+(?:\.\d+)?)/);return m?parseFloat(m[1].replace(/,/g,"")):null}).filter(f=>f!==null);return{numeric:fees.length,ascending:fees.every((f,i)=>i===0||fees[i-1]<=f)}});
  check("challenges sort fee ascending (numeric fees)",feeSort.ascending,"numeric fees on page="+feeSort.numeric+" (rest Price unverified)");
  /* plan drawer */
  await page.click("[data-plan]");await page.waitForTimeout(200);
  check("plan drawer opens with details + detail link",await ev(page,()=>{const d=document.querySelector("#plan-drawer");return d.classList.contains("open")&&d.textContent.includes("Account size")&&!!d.querySelector('a[href^="challenge.html?plan="]')}));
  await page.click("#drawer-close");await page.waitForTimeout(150);
  check("plan drawer closes",await ev(page,()=>!document.querySelector("#plan-drawer").classList.contains("open")));
  await page.click("[data-plan]");await page.waitForTimeout(200);
  await page.click('#plan-drawer a[href^="challenge.html?plan="]');await page.waitForLoadState("networkidle");
  check("challenge detail page renders pricing + rules",page.url().includes("challenge.html")&&await ev(page,()=>{const t=document.querySelector("#challenge-detail").textContent;return t.includes("Pricing")&&t.includes("Rules")&&t.includes("fictional")}));
  await ctx.close();});

 /* ---------- offers ---------- */
 section("Offers copy + empty verified state");
 await group("offers",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"offers.html");
  check("offers empty verified state shown",await ev(page,()=>document.body.textContent.includes("No verified offers yet")));
  const n=await ev(page,()=>document.querySelectorAll("[data-copy]").length);
  check("offers demo copy buttons present",n>0,n+" buttons");
  await page.click("[data-copy]");await page.waitForTimeout(300);
  check("offers copy action gives feedback toast",await ev(page,()=>{const t=document.querySelector("#toast");return t&&t.classList.contains("open")&&/copied|Code is/.test(t.textContent)}),
   await ev(page,()=>(document.querySelector("#toast")||{}).textContent||"no toast"));
  await ctx.close();});

 /* ---------- calculators ---------- */
 section("Calculators valid + invalid");
 const CALCS=[
  ["tools-challenge-fee.html","fee","-1"],["tools-challenge-planner.html","size","0"],
  ["tools-compounding.html","ratePct","-150"],["tools-drawdown.html","balance","-1"],
  ["tools-growth.html","monthlyPct","-150"],["tools-lot-size.html","riskAmount","0"],
  ["tools-margin.html","leverage","0"],["tools-pip-value.html","tickValue","0"],
  ["tools-pnl.html","lots","0"],["tools-position-size.html","riskAmount","0"],
  ["tools-profit-split.html","splitPct","101"],["tools-risk-reward.html","risk","0"],
  ["tools-rule-checker.html","balance","0"]];
 await group("calculators",async()=>{
  const {ctx,page}=await freshPage();
  for(const[file,field,bad]of CALCS){
   await goto(page,file);
   await page.click('[data-calc] button[type="submit"]');await page.waitForTimeout(200);
   const out=await ev(page,()=>(document.querySelector("#calc-out")||{}).textContent||"");
   check("calculator valid input computes: "+file,/Result/.test(out),"#calc-out="+JSON.stringify(out.trim().slice(0,80)));
   await page.fill('[data-calc] [name="'+field+'"]',bad);
   await page.click('[data-calc] button[type="submit"]');await page.waitForTimeout(200);
   const err=await ev(page,()=>{const o=document.querySelector("#calc-out");return o?o.innerHTML:""});
   check("calculator invalid input shows error: "+file+" ("+field+"="+bad+")",/role="alert"/.test(err),"#calc-out="+JSON.stringify(err.slice(0,80)));}
  await ctx.close();});

 /* ---------- journal + payout tracker ---------- */
 section("Journal + payout tracker");
 await group("journal/payout",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"tools-journal.html");
  check("journal empty state",await ev(page,()=>document.querySelector("#journal-out").textContent.includes("No journal entries")));
  await page.fill("#j-symbol","XAUUSD");await page.fill("#j-pnl","250");await page.fill("#j-note","test entry");
  await page.click('#journal-form button[type="submit"]');await page.waitForTimeout(200);
  check("journal add entry renders + persists",await ev(page,()=>document.querySelector("#journal-out").textContent.includes("XAUUSD"))&&((await storeGet(page,"journal"))||[]).length===1);
  await page.reload({waitUntil:"networkidle"});
  check("journal entry survives reload",await ev(page,()=>document.querySelector("#journal-out").textContent.includes("XAUUSD")));
  const hasDelete=await ev(page,()=>[...document.querySelectorAll("#journal-out button")].some(b=>/delete|remove/i.test(b.textContent)));
  check("journal delete control exists",hasDelete,"no delete/remove button in #journal-out (only CSV export)");
  if(hasDelete){await ev(page,()=>[...document.querySelectorAll("#journal-out button")].find(b=>/delete|remove/i.test(b.textContent)).click());await page.waitForTimeout(200);
   check("journal delete removes entry",await ev(page,()=>!document.querySelector("#journal-out").textContent.includes("XAUUSD")));}
  await goto(page,"tools-payout-tracker.html");
  check("payout tracker empty state",await ev(page,()=>document.querySelector("#payout-out").textContent.includes("No payout requests")));
  await page.fill("#p-firm","FTMO");await page.fill("#p-amount","1200");
  await page.click('#payout-form button[type="submit"]');await page.waitForTimeout(200);
  check("payout tracker add renders + persists",await ev(page,()=>document.querySelector("#payout-out").textContent.includes("FTMO"))&&((await storeGet(page,"payouts"))||[]).length===1);
  await page.fill("#p-firm","FTMO");await page.fill("#p-amount","0");
  await page.click('#payout-form button[type="submit"]');await page.waitForTimeout(200);
  check("payout tracker rejects zero amount (toast, no new row)",await ev(page,()=>document.querySelectorAll("#payout-out tbody tr").length===1&&(document.querySelector("#toast")||{}).textContent.includes("above zero")));
  await ctx.close();});

 /* ---------- cases ---------- */
 section("Case submission + tracking");
 await group("cases",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"cases.html");
  await page.fill("#case-amount","2400");await page.fill("#case-chronology","2026-12-01 payout requested");
  await page.click('#case-form button[type="submit"]');await page.waitForTimeout(200);
  check("case submit without consent is blocked",await ev(page,()=>(document.querySelector("#toast")||{}).textContent.includes("confirm")&&!document.querySelector("#case-out").textContent.includes("Demo case created")));
  await page.check("#case-consent-contact");
  await page.click('#case-form button[type="submit"]');await page.waitForTimeout(200);
  const out=await ev(page,()=>document.querySelector("#case-out").textContent);
  const m=out.match(/FC-DEMO-\d+/);
  check("case submission creates reference",!!m,out.trim().slice(0,100));
  if(m){
   await page.fill("#case-ref",m[0]);
   await page.click('#case-track-form button[type="submit"]');await page.waitForTimeout(200);
   check("case tracking shows 13-stage timeline",await ev(page,()=>document.querySelectorAll("#case-track-out .timeline li").length===13));}
  await page.fill("#case-ref","FC-DEMO-1001");
  await page.click('#case-track-form button[type="submit"]');await page.waitForTimeout(200);
  check("seeded demo case tracks",await ev(page,()=>document.querySelector("#case-track-out").textContent.includes("FC-DEMO-1001")));
  await page.fill("#case-ref","FC-DEMO-9999");
  await page.click('#case-track-form button[type="submit"]');await page.waitForTimeout(200);
  check("unknown case reference empty state",await ev(page,()=>document.querySelector("#case-track-out").textContent.includes("No demo case")));
  await ctx.close();});

 /* ---------- auth modal ---------- */
 section("Demo account create + sign-out");
 await group("auth",async()=>{
  const {ctx,page}=await freshPage();
  await goto(page,"index.html");
  await page.click("[data-auth]");await page.waitForTimeout(200);
  check("auth modal opens + focuses name",await ev(page,()=>document.querySelector("#auth-modal").classList.contains("open")&&document.activeElement.id==="auth-name"));
  await page.keyboard.press("Escape");await page.waitForTimeout(150);
  check("Escape closes auth modal",await ev(page,()=>!document.querySelector("#auth-modal").classList.contains("open")));
  await page.click("[data-auth]");await page.waitForTimeout(150);
  await page.fill("#auth-name","Test Trader");
  await page.click('#auth-form button[type="submit"]');
  await page.waitForURL(/demo-portals\.html/,{timeout:5000}).catch(()=>{});
  await page.waitForTimeout(300);
  const user=await storeGet(page,"demoUser");
  check("demo account create stores user + lands on portals",page.url().includes("demo-portals.html")&&!!user&&user.name==="Test Trader",JSON.stringify(user));
  const signOut=await ev(page,()=>[...document.querySelectorAll("button,a")].some(e=>/sign out|log out|clear.*(account|demo user)/i.test(e.textContent)));
  check("demo account sign-out/clear control exists",signOut,"no sign-out control clears fc2_demoUser (portal logout only clears portalSession)");
  await ctx.close();});

 /* ---------- portals ---------- */
 section("Demo portals (5) enter / filter / actions / logout");
 const PORTALS=[["Trader","dashboard.html"],["Partner / Firm","portal-firm.html"],
  ["Support / Moderator","portal-support.html"],["Admin","portal-admin.html"],["Super Admin","portal-super-admin.html"]];
 for(const[role,href]of PORTALS){
  await group("portal "+role,async()=>{
   const {ctx,page}=await freshPage();
   await goto(page,"demo-portals.html");
   await page.click('[data-enter-portal="'+role+'"]');
   await page.waitForLoadState("networkidle");await page.waitForTimeout(200);
   check("portal enter: "+role+" -> "+href,page.url().includes(href)&&await ev(page,r=>document.querySelector("#portal-session").textContent.includes(r.split(" /")[0]),role));
   check("portal filter input present: "+role,await ev(page,()=>!!document.querySelector("#portal-filter")));
   await page.fill("#portal-filter","zzzzqq");await page.waitForTimeout(200);
   check("portal filter hides non-matching rows: "+role,await ev(page,()=>[...document.querySelectorAll("[data-row]")].every(r=>r.style.display==="none")));
   await page.fill("#portal-filter","");await page.waitForTimeout(200);
   check("portal filter clear restores rows: "+role,await ev(page,()=>[...document.querySelectorAll("[data-row]")].some(r=>r.style.display!=="none")));
   if(role==="Trader"){
    await page.selectOption("#pref-digest","Daily");
    await page.click('#trader-prefs button[type="submit"]');await page.waitForTimeout(200);
    const prefs=await storeGet(page,"portalPrefs");
    check("trader prefs save persists",!!prefs&&prefs.digest==="Daily",JSON.stringify(prefs));}
   if(role==="Partner / Firm"){
    await page.fill("#reply-text","Draft reply from test");
    await page.click('#partner-reply button[type="submit"]');await page.waitForTimeout(200);
    check("partner draft save persists",(await storeGet(page,"partnerDraft"))==="Draft reply from test");
    await page.reload({waitUntil:"networkidle"});
    check("partner draft survives reload",await ev(page,()=>document.querySelector("#reply-text").value==="Draft reply from test"));}
   if(role==="Support / Moderator"||role==="Admin"){
    await page.click("[data-case-action]");await page.waitForTimeout(200);
    check(role+" case action button logs + disables",await ev(page,()=>{const b=document.querySelector("[data-case-action]");return b.disabled&&b.textContent.includes("advanced")})&&((await storeGet(page,"caseActions"))||[]).length===1);}
   if(role==="Admin"){
    await page.fill("#announce-text","Interaction test announcement");
    await page.check("#announce-on");
    await page.click('#announce-form button[type="submit"]');await page.waitForTimeout(200);
    await goto(page,"index.html");
    check("admin announcement shows on homepage #announcement-bar",await ev(page,()=>{const b=document.querySelector("#announcement-bar");return !b.hidden&&b.textContent.includes("Interaction test announcement")}));
    await goto(page,href);}
   if(role==="Super Admin"){
    const flag=await ev(page,()=>{const c=document.querySelector("[data-role-flag]");return c?c.dataset.roleFlag:null});
    check("super admin role flags present",!!flag);
    if(flag){await page.click('[data-role-flag="'+flag+'"]');await page.waitForTimeout(200);
     const flags=await storeGet(page,"roleFlags");
     check("super admin role flag toggle persists",!!flags&&flags[flag]===false,JSON.stringify(flags));}}
   await page.click("#portal-logout");await page.waitForTimeout(200);
   check("portal logout clears session: "+role,await ev(page,()=>document.querySelector("#portal-session").textContent.includes("No demo session"))&&(await storeGet(page,"portalSession"))===null);
   await ctx.close();});}

 /* ---------- mobile ---------- */
 section("Mobile viewport");
 await group("mobile",async()=>{
  const {ctx,page}=await freshPage(390,844);
  await goto(page,"firms.html");
  check("mobile bottom nav visible",await ev(page,()=>{const n=document.querySelector(".bottom-nav");return getComputedStyle(n).display!=="none"&&n.getBoundingClientRect().height>0}));
  check("mobile bottom nav active = current page",await ev(page,()=>{const a=document.querySelector(".bottom-nav a.active");return a&&a.getAttribute("href")==="firms.html"}));
  check("mobile search hidden until toggled",await ev(page,()=>getComputedStyle(document.querySelector(".gsearch")).display==="none"));
  await page.click("#search-btn");await page.waitForTimeout(200);
  check("mobile search toggle opens + focuses input",await ev(page,()=>document.querySelector(".gsearch").classList.contains("mobile-open")&&getComputedStyle(document.querySelector(".gsearch")).display!=="none"&&document.activeElement.id==="global-search"));
  await page.fill("#global-search","ftmo");await page.waitForTimeout(200);
  check("mobile search returns results",await ev(page,()=>!!document.querySelector('#search-results a[href="firm.html?firm=ftmo"]')));
  await page.click(".bottom-nav a[href='cases.html']");await page.waitForLoadState("networkidle");
  check("mobile bottom nav navigates + active moves",page.url().includes("cases.html")&&await ev(page,()=>{const a=document.querySelector(".bottom-nav a.active");return a&&a.getAttribute("href")==="cases.html"}));
  await ctx.close();});

 /* ---------- console cleanliness per page ---------- */
 section("Console / page errors per page (any error fails that page)");
 const visited=[...pageErrors.keys()].sort();
 if(!visited.length)check("no console/page errors anywhere",true);
 for(const p of visited){
  const errs=[...new Set(pageErrors.get(p))];
  check("console clean: "+p,errs.length===0,errs.slice(0,3).join(" | "));}

 await browser.close();server.close();
 console.log("\nInteractions: "+pass+" passed, "+fail+" failed, "+(pass+fail)+" total");
 if(failures.length){console.log("Failures:");failures.forEach(f=>console.log(" - "+f));}
 process.exit(fail?1:0);
})().catch(e=>{console.error(e);process.exit(2)});
