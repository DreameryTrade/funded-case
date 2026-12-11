const {chromium}=require("/tmp/pw/node_modules/playwright-core");
const http=require("http"),fs=require("fs"),path=require("path");
const ROOT=path.join(__dirname,"..");
const MIME={".html":"text/html",".css":"text/css",".js":"text/javascript",".webp":"image/webp",".jpg":"image/jpeg",".png":"image/png",".svg":"image/svg+xml",".ico":"image/x-icon"};
const server=http.createServer((req,res)=>{let url=decodeURIComponent(req.url.split("?")[0]);if(url==="/")url="/index.html";const f=path.join(ROOT,url);if(!f.startsWith(ROOT)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);res.end();return}res.writeHead(200,{"Content-Type":MIME[path.extname(f)]||"application/octet-stream"});fs.createReadStream(f).pipe(res)});
(async()=>{await new Promise(r=>server.listen(0,"127.0.0.1",r));const base=`http://127.0.0.1:${server.address().port}`;
const exe=process.env.HOME+"/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell";
const browser=await chromium.launch({executablePath:exe});const out=path.join(ROOT,"screenshots");
const pages=[["home","index.html"],["firms","firms.html"],["firm","firm.html?firm=ftmo"],["challenges","challenges.html"],["offers","offers.html"],["compare","compare.html?firms=ftmo,the5ers"],["tools","tools.html"],["cases","cases.html"],["portal-admin","portal-admin.html"],["dashboard","dashboard.html"]];
let n=0;
for(const [name,url] of pages)for(const [w,h,lab] of [[1440,900,"1440"],[390,844,"390"]])for(const theme of ["dark","light"]){
 const ctx=await browser.newContext({viewport:{width:w,height:h}});const page=await ctx.newPage();
 await page.goto(base+"/"+url,{waitUntil:"networkidle"});
 await page.evaluate(t=>{localStorage.setItem("fc2_theme",JSON.stringify(t));document.documentElement.dataset.theme=t},theme);
 await page.waitForTimeout(600);
 await page.screenshot({path:path.join(out,`merge-${name}-${lab}-${theme}.png`)});n++;
 if(name==="firms"&&lab==="390"){await page.evaluate(()=>{const c=document.querySelector(".firm-card");if(c)c.scrollIntoView()});await page.waitForTimeout(400);await page.screenshot({path:path.join(out,`merge-firmcard-390-${theme}.png`)});n++}
 if(name==="home"&&lab==="1440"){await page.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));await page.waitForTimeout(400);await page.screenshot({path:path.join(out,`merge-footer-1440-${theme}.png`)});n++}
 await ctx.close();}
console.log("merge screenshots",n);await browser.close();server.close()})();
