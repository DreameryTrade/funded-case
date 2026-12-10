/* Funded Case V2 app logic. Demo data stays in this browser (localStorage fc2_*). */
(function(){
"use strict";
const $=(s,r)=>(r||document).querySelector(s), $$=(s,r)=>Array.from((r||document).querySelectorAll(s));
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const money=(n,c)=>{if(n==null||isNaN(n))return"—";try{return new Intl.NumberFormat("en-US",{style:"currency",currency:c||"USD",maximumFractionDigits:2}).format(n)}catch(e){return (c||"USD")+" "+Number(n).toFixed(2)}};
const num=v=>{const n=parseFloat(v);return isFinite(n)?n:NaN};
/* ---- calculators (pure, unit-tested) ---- */
const CALC={
 drawdown:function(o){const bal=num(o.balance),d=num(o.dailyPct),m=num(o.maxPct);if(!(bal>0)||!(d>=0&&d<=100)||!(m>=0&&m<=100))return{error:"Enter a positive balance and percentages between 0 and 100."};
  return{dailyLimit:bal*d/100,dailyFloor:bal-bal*d/100,maxLimit:bal*m/100,maxFloor:bal-bal*m/100};},
 profitSplit:function(o){const p=num(o.profit),s=num(o.splitPct),fee=num(o.fees||0);if(!(p>=0)||!(s>=0&&s<=100)||!(fee>=0))return{error:"Profit and fees must be zero or more; split must be 0–100%."};
  const yours=p*s/100;return{yours:yours,firm:p-yours,net:yours-fee};},
 challengeFee:function(o){const fee=num(o.fee),resets=num(o.resets||0),resetFee=num(o.resetFee||0),act=num(o.activation||0),addons=num(o.addons||0);
  if(!(fee>=0)||!(resets>=0&&Number.isInteger(resets))||!(resetFee>=0)||!(act>=0)||!(addons>=0))return{error:"Fees must be zero or more; resets must be a whole number."};
  return{total:fee+resets*resetFee+act+addons};},
 positionSize:function(o){const risk=num(o.riskAmount),stop=num(o.stopUnits),val=num(o.valuePerUnit);if(!(risk>0)||!(stop>0)||!(val>0))return{error:"Risk amount, stop distance and value per unit must all be above zero. We never assume a pip/tick value — enter your instrument's value."};
  return{units:risk/(stop*val)};},
 margin:function(o){const notional=num(o.notional),lev=num(o.leverage);if(!(notional>0)||!(lev>0))return{error:"Notional and leverage must be above zero."};
  return{margin:notional/lev};},
 riskReward:function(o){const risk=num(o.risk),reward=num(o.reward);if(!(risk>0)||!(reward>0))return{error:"Risk and reward must be above zero."};
  const rr=reward/risk;return{ratio:rr,breakEvenWinRate:100/(1+rr)};},
 compounding:function(o){const start=num(o.start),rate=num(o.ratePct),periods=num(o.periods);if(!(start>=0)||!(rate>-100)||!(periods>=0&&Number.isInteger(periods)&&periods<=600))return{error:"Start must be zero or more, rate above -100%, periods a whole number up to 600."};
  return{end:start*Math.pow(1+rate/100,periods)};},
 challengePlanner:function(o){const size=num(o.size),target=num(o.targetPct),days=num(o.days);if(!(size>0)||!(target>0)||!(days>0&&Number.isInteger(days)))return{error:"Account size and target must be above zero; days must be a whole number above zero."};
  const total=size*target/100;return{totalTarget:total,perDay:total/days,perDayPct:target/days};},
 pipValue:function(o){const tick=num(o.tickValue),ticks=num(o.ticksPerPip);if(!(tick>0)||!(ticks>0))return{error:"Tick value and ticks per pip must be above zero. Check your instrument specification."};return{pipValuePerLot:tick*ticks};},
 lotSize:function(o){const risk=num(o.riskAmount),stop=num(o.stopPips),pv=num(o.pipValue);if(!(risk>0)||!(stop>0)||!(pv>0))return{error:"Risk, stop in pips and pip value per lot must be above zero."};return{lots:risk/(stop*pv)};},
 pnl:function(o){const lots=num(o.lots),pips=num(o.pips),pv=num(o.pipValue),costs=num(o.costs||0);if(!(lots>0)||isNaN(pips)||!(pv>0)||!(costs>=0))return{error:"Lots and pip value must be above zero; pips may be negative for a loss."};return{gross:lots*pips*pv,net:lots*pips*pv-costs};},
 growth:function(o){const start=num(o.start),monthly=num(o.monthlyPct),months=num(o.months);if(!(start>=0)||!(monthly>-100)||!(months>=0&&Number.isInteger(months)&&months<=240))return{error:"Start zero or more, monthly rate above -100%, months a whole number up to 240."};return{end:start*Math.pow(1+monthly/100,months)};},
 ruleChecker:function(o){const bal=num(o.balance),dailyUsed=num(o.dailyUsedPct),planned=num(o.plannedRiskPct),dailyLimit=num(o.dailyLimitPct);
  if(!(bal>0)||!(dailyUsed>=0)||!(planned>=0)||!(dailyLimit>0))return{error:"Enter a positive balance and non-negative percentages with a daily limit above zero."};
  const total=dailyUsed+planned;return{totalUsedPct:total,remainingPct:dailyLimit-total,withinLimit:total<=dailyLimit,plannedAmount:bal*planned/100};}
};
if(typeof module!=="undefined"&&module.exports){module.exports={CALC:CALC};return;}
window.FC_CALC=CALC;
const D=window.FC2;const params=new URLSearchParams(location.search);
const fixtureMode=params.get("demo")==="fixtures"||/sandbox\.html$/.test(location.pathname);
const FIRMS=fixtureMode?D.fixtureFirms():D.REAL_FIRMS;
const PLANS=D.fixturePlans();
const store={get(k,d){try{const v=localStorage.getItem("fc2_"+k);return v?JSON.parse(v):d}catch(e){return d}},set(k,v){try{localStorage.setItem("fc2_"+k,JSON.stringify(v))}catch(e){}}};
function toast(msg){let t=$("#toast");if(!t){t=document.createElement("div");t.id="toast";t.className="toast";t.setAttribute("role","status");document.body.appendChild(t)}t.textContent=msg;t.classList.add("open");setTimeout(()=>t.classList.remove("open"),3200)}
/* theme */
function initTheme(){const b=$("#theme-toggle");if(!b)return;const sync=()=>{b.textContent=document.documentElement.dataset.theme==="light"?"Dark":"Light";b.setAttribute("aria-label","Switch colour theme")};sync();
 b.addEventListener("click",()=>{const next=document.documentElement.dataset.theme==="light"?"dark":"light";document.documentElement.dataset.theme=next;store.set("theme",next);sync();toast(next==="light"?"Light theme on":"Dark theme on")});}
/* mega menu + mobile search */
function initNav(){const btn=$("#menu-btn"),mega=$("#mega");if(btn&&mega){btn.addEventListener("click",()=>{const open=mega.classList.toggle("open");btn.setAttribute("aria-expanded",open)});document.addEventListener("keydown",e=>{if(e.key==="Escape"){mega.classList.remove("open");btn.setAttribute("aria-expanded","false");btn.focus()}});document.addEventListener("click",e=>{if(!mega.contains(e.target)&&e.target!==btn){mega.classList.remove("open");btn.setAttribute("aria-expanded","false")}})}
 const sb=$("#search-btn"),gs=$(".gsearch");if(sb&&gs)sb.addEventListener("click",()=>{gs.classList.toggle("mobile-open");const i=$("#global-search");if(i)i.focus()});}
/* grouped global search */
function initSearch(){const input=$("#global-search"),box=$("#search-results");if(!input||!box)return;
 const items=[].concat(D.REAL_FIRMS.map(f=>({label:f.name,group:"Firms",href:"firm.html?firm="+f.slug})),
  D.TOOLS.map(t=>({label:t.name,group:"Tools",href:"tools-"+t.slug+".html"})),
  D.ARTICLES.map(a=>({label:a.title,group:"Insights",href:"article.html?slug="+a.slug})),
  [{label:"Payout case support",group:"Support",href:"cases.html"},{label:"Compare firms",group:"Discover",href:"compare.html"},{label:"Challenges (demo dataset)",group:"Discover",href:"challenges.html"},{label:"Offers",group:"Discover",href:"offers.html"}]);
 input.addEventListener("input",()=>{const q=input.value.trim().toLowerCase();if(q.length<2){box.classList.remove("open");box.innerHTML="";return}
  const hits=items.filter(i=>i.label.toLowerCase().includes(q)).slice(0,9);
  box.innerHTML=hits.length?hits.map(h=>'<a href="'+h.href+'"><span>'+esc(h.label)+'</span><span class="badge">'+esc(h.group)+'</span></a>').join(""):'<div class="empty">No matches. Try a firm, tool or guide name.</div>';
  box.classList.add("open")});
 document.addEventListener("click",e=>{if(!box.contains(e.target)&&e.target!==input)box.classList.remove("open")});}
/* favourites + compare tray */
const favs=()=>store.get("favs",[]),comp=()=>store.get("compare",[]);
function renderTray(){let tray=$("#tray");if(!tray){tray=document.createElement("div");tray.id="tray";tray.className="tray";document.body.appendChild(tray)}
 const c=comp();if(!c.length){tray.classList.remove("open");tray.innerHTML="";return}
 tray.innerHTML="<b>Compare ("+c.length+"/4):</b> "+c.map(s=>{const f=D.REAL_FIRMS.concat(D.fixtureFirms()).find(x=>x.slug===s);return '<span class="badge">'+esc(f?f.name:s)+'</span>'}).join(" ")+
  ' <a class="btn btn-gold btn-sm" href="compare.html?firms='+encodeURIComponent(c.join(","))+'">Compare now</a> <button class="btn btn-sm" id="tray-clear" type="button">Clear</button>';
 tray.classList.add("open");const cl=$("#tray-clear");if(cl)cl.addEventListener("click",()=>{store.set("compare",[]);renderTray();syncCompareBoxes();toast("Compare list cleared")});}
function syncCompareBoxes(){const c=comp();$$("[data-compare]").forEach(b=>{b.checked=c.includes(b.dataset.compare)})}
document.addEventListener("click",e=>{
 const fav=e.target.closest("[data-fav]");if(fav){const slug=fav.dataset.fav;let f=favs();const on=f.includes(slug);f=on?f.filter(x=>x!==slug):f.concat(slug);store.set("favs",f);fav.textContent=on?"Save":"Saved";fav.setAttribute("aria-pressed",String(!on));toast(on?"Removed from favourites":"Saved to favourites (this browser only)");return}
 const copy=e.target.closest("[data-copy]");if(copy){const code=copy.dataset.copy;if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(code).then(()=>toast("Code copied: "+code)).catch(()=>toast("Copy failed — code is: "+code))}else toast("Code is: "+code);return}
});
document.addEventListener("change",e=>{const b=e.target.closest("[data-compare]");if(!b)return;let c=comp();
 if(b.checked){if(c.length>=4){b.checked=false;toast("Compare holds up to 4 firms. Remove one first.");return}c.push(b.dataset.compare)}else c=c.filter(x=>x!==b.dataset.compare);
 store.set("compare",c);renderTray();});
/* firm table rendering */
function firmRow(f){const saved=favs().includes(f.slug);
 return "<tr><td><div class=\"firm-cell\"><span class=\"monogram\" aria-hidden=\"true\">"+esc(f.monogram)+"</span><span>"+esc(f.name)+"<br><span class=\"badge\">"+(fixtureMode?"Fictional fixture":"Data not yet verified")+"</span></span></div></td>"+
 "<td>"+(f.rating?esc(f.rating):"No verified reviews yet")+"</td><td>"+esc(f.jurisdiction||"Not yet verified")+"</td><td>"+(f.yearsOperating?esc(f.yearsOperating)+" yrs":"—")+"</td>"+
 "<td>"+esc(f.assets.length?f.assets.join(", "):(f.marketHint+" (unverified)"))+"</td><td>"+esc(f.platforms.length?f.platforms.join(", "):"Not yet verified")+"</td>"+
 "<td>"+(f.maxAllocation?money(f.maxAllocation):"Not yet verified")+"</td><td>"+esc(f.promotion||"No verified offer")+"</td>"+
 "<td><button class=\"btn btn-sm\" type=\"button\" data-fav=\""+esc(f.slug)+"\" aria-pressed=\""+saved+"\">"+(saved?"Saved":"Save")+"</button></td>"+
 "<td><label class=\"small\"><input type=\"checkbox\" data-compare=\""+esc(f.slug)+"\"> Compare</label></td>"+
 "<td><a class=\"btn btn-gold btn-sm\" href=\"firm.html?firm="+esc(f.slug)+(fixtureMode?"&demo=fixtures":"")+"\">Profile</a></td></tr>";}
function renderFirmTable(el,list){if(!el)return;
 el.innerHTML=list.length?'<div class="table-wrap"><table class="data"><thead><tr><th>Firm</th><th>Rating / reviews</th><th>Jurisdiction</th><th>Years</th><th>Assets</th><th>Platforms</th><th>Max allocation</th><th>Promotion</th><th>Save</th><th>Compare</th><th></th></tr></thead><tbody>'+list.map(firmRow).join("")+"</tbody></table></div>"
 :'<div class="card empty"><h3>No firms match those filters</h3><p>Try widening the market or clearing the search.</p></div>';
 syncCompareBoxes();}
function planRow(p){return "<tr><td><div class=\"firm-cell\"><span class=\"monogram\">"+esc(p.firmName.slice(0,2).toUpperCase())+"</span><span>"+esc(p.firmName)+"<br><span class=\"muted small\">"+esc(p.name)+"</span></span></div></td>"+
 "<td>"+money(p.size,p.currency)+"</td><td>"+(p.steps===0?"Instant":p.steps+"-step")+"</td><td>"+(p.targets.length?p.targets.map(t=>t+"%").join(" / "):"—")+"</td>"+
 "<td>"+p.dailyLossPct+"%</td><td>"+p.maxLossPct+"%<br><span class=\"muted small\">"+esc(p.drawdownType)+"</span></td><td>"+esc(p.leverageOrContracts)+"</td>"+
 "<td>"+p.profitSplitPct+"%</td><td>"+p.firstPayoutDays+"d / every "+p.payoutCycleDays+"d</td><td><b>"+money(p.fee,p.currency)+"</b><br><span class=\"muted small\">"+esc(p.billing)+"</span></td>"+
 "<td><button class=\"btn btn-sm\" type=\"button\" data-plan=\""+esc(p.id)+"\">Details</button></td></tr>";}
function renderPlanTable(el,list){if(!el)return;
 el.innerHTML=list.length?'<div class="table-wrap"><table class="data"><thead><tr><th>Firm / plan (fictional)</th><th>Size</th><th>Steps</th><th>Targets</th><th>Daily loss</th><th>Max loss</th><th>Leverage / contracts</th><th>Split</th><th>Payout</th><th>Fee</th><th></th></tr></thead><tbody>'+list.map(planRow).join("")+"</tbody></table></div>"
 :'<div class="card empty"><h3>No plans match those filters</h3><p>Reset the filters to see the full fictional dataset.</p></div>';}
/* homepage tabs */
function initHomeTabs(){const wrap=$("#home-tabs");if(!wrap)return;const panels={firms:$("#tab-firms"),challenges:$("#tab-challenges"),offers:$("#tab-offers"),reviews:$("#tab-reviews")};
 function show(key){Object.keys(panels).forEach(k=>{if(panels[k])panels[k].hidden=k!==key});$$("#home-tabs [data-tab]").forEach(b=>b.classList.toggle("active",b.dataset.tab===key));
  const u=new URL(location.href);u.searchParams.set("tab",key);history.replaceState(null,"",u);}
 $$("#home-tabs [data-tab]").forEach(b=>b.addEventListener("click",()=>show(b.dataset.tab)));
 const initial=params.get("tab");show(panels[initial]?initial:"firms");
 renderFirmTable($("#home-firm-table"),FIRMS.slice(0,20));
 renderPlanTable($("#home-plan-table"),PLANS.slice(0,10));}
/* directory / challenges filters */
function initDirectory(){const el=$("#directory-table");if(!el)return;const q=$("#f-q"),market=$("#f-market"),sort=$("#f-sort"),count=$("#f-count"),more=$("#f-more");let limit=10;
 function apply(){let list=FIRMS.slice();const query=(q&&q.value||"").toLowerCase();const m=market&&market.value;
  if(query)list=list.filter(f=>f.name.toLowerCase().includes(query));
  if(m)list=list.filter(f=>(f.markets.length?f.markets:[f.marketHint]).includes(m));
  if(sort&&sort.value==="az")list.sort((a,b)=>a.name.localeCompare(b.name));
  if(sort&&sort.value==="new")list.sort((a,b)=>String(b.addedAt).localeCompare(String(a.addedAt)));
  if(count)count.textContent=list.length+" of "+FIRMS.length+" firms shown"+(fixtureMode?" (fictional fixture dataset)":" (real-brand directory, data not yet verified)");
  renderFirmTable(el,list.slice(0,limit));if(more)more.hidden=list.length<=limit;
  const u=new URL(location.href);if(query)u.searchParams.set("q",query);else u.searchParams.delete("q");if(m)u.searchParams.set("market",m);else u.searchParams.delete("market");history.replaceState(null,"",u);}
 [q,market,sort].forEach(x=>x&&x.addEventListener("input",()=>{limit=10;apply()}));
 const reset=$("#f-reset");if(reset)reset.addEventListener("click",()=>{if(q)q.value="";if(market)market.value="";if(sort)sort.value="relevance";limit=10;apply()});
 if(more)more.addEventListener("click",()=>{limit+=10;apply()});
 if(params.get("q")&&q)q.value=params.get("q");if(params.get("market")&&market)market.value=params.get("market");const hub={"forex.html":"Forex/CFD","futures.html":"Futures","crypto.html":"Crypto","perpetuals.html":"Perpetuals"}[location.pathname.split("/").pop()];if(hub&&market&&!params.get("market"))market.value=hub;apply();}
function initChallenges(){const el=$("#challenge-table");if(!el)return;const q=$("#c-q"),market=$("#c-market"),steps=$("#c-steps"),maxFee=$("#c-maxfee"),minSize=$("#c-minsize"),sort=$("#c-sort"),count=$("#c-count");let limit=15;
 function apply(){let list=PLANS.slice();const query=(q&&q.value||"").toLowerCase();
  if(query)list=list.filter(p=>p.firmName.toLowerCase().includes(query)||p.name.toLowerCase().includes(query));
  if(market&&market.value)list=list.filter(p=>p.market===market.value);
  if(steps&&steps.value!=="")list=list.filter(p=>p.steps===parseInt(steps.value,10));
  if(maxFee&&maxFee.value)list=list.filter(p=>p.fee<=num(maxFee.value));
  if(minSize&&minSize.value)list=list.filter(p=>p.size>=num(minSize.value));
  if(sort&&sort.value==="fee-asc")list.sort((a,b)=>a.fee-b.fee);if(sort&&sort.value==="fee-desc")list.sort((a,b)=>b.fee-a.fee);
  if(sort&&sort.value==="size-desc")list.sort((a,b)=>b.size-a.size);if(sort&&sort.value==="split-desc")list.sort((a,b)=>b.profitSplitPct-a.profitSplitPct);
  if(count)count.textContent=list.length+" fictional plans match (demo dataset — not real offers)";
  renderPlanTable(el,list.slice(0,limit));const more=$("#c-more");if(more)more.hidden=list.length<=limit;}
 [q,market,steps,maxFee,minSize,sort].forEach(x=>x&&x.addEventListener("input",()=>{limit=15;apply()}));
 const reset=$("#c-reset");if(reset)reset.addEventListener("click",()=>{[q,maxFee,minSize].forEach(x=>x&&(x.value=""));[market,steps].forEach(x=>x&&(x.value=""));if(sort)sort.value="relevance";limit=15;apply()});
 const more=$("#c-more");if(more)more.addEventListener("click",()=>{limit+=15;apply()});apply();}
document.addEventListener("click",e=>{const b=e.target.closest("[data-plan]");if(!b)return;const p=PLANS.find(x=>x.id===b.dataset.plan);const d=$("#plan-drawer");if(!p||!d)return;
 d.innerHTML='<button class="btn btn-sm" type="button" id="drawer-close">Close</button><h2 style="margin-top:14px">'+esc(p.firmName)+'</h2><p class="muted">'+esc(p.name)+' · '+esc(p.market)+' · fictional demo plan</p>'+
 [["Account size",money(p.size,p.currency)],["Steps",p.steps===0?"Instant":p.steps],["Profit targets",p.targets.length?p.targets.join("% / ")+"%":"—"],["Daily loss",p.dailyLossPct+"%"],["Max loss",p.maxLossPct+"% ("+p.drawdownType+")"],["Leverage / contracts",p.leverageOrContracts],["Profit split",p.profitSplitPct+"%"],["First payout",p.firstPayoutDays+" days"],["Payout cycle","Every "+p.payoutCycleDays+" days"],["Fee",money(p.fee,p.currency)+" · "+p.billing],["Activation fee",money(p.activationFee,p.currency)],["Reset fee",money(p.resetFee,p.currency)],["News trading",p.news],["EA / automation",p.ea],["Weekend holding",p.weekend],["Consistency",p.consistency],["Minimum trading days",p.minDays]].map(r=>'<p><b>'+esc(r[0])+':</b> '+esc(r[1])+'</p>').join("")+
 '<p><a class="btn btn-gold btn-sm" href="challenge.html?plan='+esc(p.id)+'">Full challenge detail</a></p><div class="notice">Fictional plan for layout testing. There is no real purchase link. Real plans appear here only after verification against official terms.</div>';
 d.classList.add("open");const c=$("#drawer-close");if(c)c.addEventListener("click",()=>{d.classList.remove("open");b.focus()});});
/* firm profile */
function initProfile(){const el=$("#profile");if(!el)return;const slug=params.get("firm")||"ftmo";
 const f=D.REAL_FIRMS.concat(D.fixtureFirms()).find(x=>x.slug===slug);
 if(!f){el.innerHTML='<div class="card empty"><h2>Firm not found</h2><p>That profile does not exist in this build. <a href="firms.html">Browse the directory</a>.</p></div>';return}
 const plans=PLANS.filter(p=>p.firmSlug===slug);
 el.innerHTML='<div class="card"><div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><span class="monogram" style="width:56px;height:56px;font-size:20px">'+esc(f.monogram)+'</span><div><h1 style="font-size:32px">'+esc(f.name)+'</h1><p class="muted" style="margin:0">'+(f.officialSite?'Official site: <a href="'+esc(f.officialSite)+'" target="_blank" rel="noopener">'+esc(f.officialSite.replace("https://",""))+'</a> · ':"Fictional fixture firm · ")+'Verification status: <b>'+esc(f.verification.status)+'</b></p></div>'+
 '<div style="margin-left:auto;display:flex;gap:8px;flex-wrap:wrap"><button class="btn btn-sm" type="button" data-fav="'+esc(f.slug)+'">Save</button><label class="btn btn-sm"><input type="checkbox" data-compare="'+esc(f.slug)+'"> Compare</label><button class="btn btn-sm" type="button" data-copy="'+esc(location.href)+'">Copy profile link</button></div></div></div>'+
 '<div class="tabs" role="tablist">'+["Overview","Plans","Rules","Payouts","Platforms & payments","Restrictions","Reviews","Public cases","FAQ","Corrections"].map((t,i)=>'<a href="#sec-'+i+'" class="'+(i===0?"active":"")+'">'+t+'</a>').join("")+'</div>'+
 '<section class="card" id="sec-0"><h2>Overview</h2><p class="muted">'+(f.officialSite?"This real-brand profile is a shell pending verification. Funded Case has not yet verified this firm's current plans, rules, payout terms or restrictions against its official terms, so no figures are published here yet. That is deliberate: V1 illustrative scores, fees and quotes attached to real firms were removed in V2.":"Fictional fixture profile used to test layout and interactions. Not a real firm.")+'</p><p><span class="badge amber">Data not yet verified</span> <span class="badge">No verified reviews yet</span> <span class="badge">No verified offer</span></p></section>'+
 '<section class="section" id="sec-1"><h2>Plans</h2>'+(plans.length?'<div id="profile-plans"></div>':'<div class="card empty">No verified plans published yet. Plans appear only after checking official terms, with source and checked date.</div>')+'</section>'+
 '<section class="card" id="sec-2"><h2>Rules</h2><p class="muted">No verified rule set published yet. When verified, every rule will state the plan it applies to, the source terms version and the checked date. See the <a href="rules.html">rules matrix</a> for definitions.</p></section>'+
 '<section class="card" id="sec-3" style="margin-top:14px"><h2>Payout terms</h2><p class="muted">Not yet verified. First payout timing, cycle, minimum, methods and split will be published only with a source. Payouts are never guaranteed by Funded Case.</p></section>'+
 '<section class="card" id="sec-4" style="margin-top:14px"><h2>Platforms, assets & payment methods</h2><p class="muted">'+(f.platforms.length?esc(f.platforms.join(", "))+" (fictional)":"Not yet verified.")+'</p></section>'+
 '<section class="card" id="sec-5" style="margin-top:14px"><h2>Country restrictions</h2><p class="muted">Not yet verified. Always confirm eligibility for your country on the official site before paying any fee.</p></section>'+
 '<section class="card" id="sec-6" style="margin-top:14px"><h2>Reviews</h2><p class="muted">No verified reviews yet for this firm on Funded Case. We do not import or invent review counts. <a href="reviews.html">How reviews will work</a>.</p></section>'+
 '<section class="card" id="sec-7" style="margin-top:14px"><h2>Public cases</h2><p class="muted">No public cases for this firm. Demo case summaries use fictional firms only — see <a href="cases.html">case support</a>.</p></section>'+
 '<section class="card" id="sec-8" style="margin-top:14px"><h2>FAQ</h2><p class="muted">Firm-specific FAQs will be added from verified sources. General questions are answered in the <a href="faq.html">FAQ</a>.</p></section>'+
 '<section class="card" id="sec-9" style="margin-top:14px"><h2>Correction history</h2><p class="muted">No corrections recorded yet. Firms and traders can request a correction via <a href="corrections.html">corrections & appeals</a>; changes will be logged here with dates.</p></section>';
 if(plans.length)renderPlanTable($("#profile-plans"),plans);syncCompareBoxes();}
/* compare */
function initCompare(){const el=$("#compare-out");if(!el)return;const fromUrl=(params.get("firms")||"").split(",").filter(Boolean);
 let selected=fromUrl.length?fromUrl.slice(0,4):comp();
 const all=D.REAL_FIRMS.concat(D.fixtureFirms());
 function draw(){const firms=selected.map(s=>all.find(f=>f.slug===s)).filter(Boolean);
  const picker='<div class="filters"><div class="field"><label for="cmp-add">Add a firm (max 4)</label><select id="cmp-add"><option value="">Choose…</option>'+all.map(f=>'<option value="'+esc(f.slug)+'">'+esc(f.name)+'</option>').join("")+'</select></div>'+
  '<label class="checks"><label><input type="checkbox" id="cmp-diff"> Differences only</label></label><button class="btn btn-sm" type="button" id="cmp-share">Copy share link</button><button class="btn btn-sm" type="button" onclick="window.print()">Print</button></div>';
  if(firms.length<2){el.innerHTML=picker+'<div class="card empty"><h3>Select at least 2 firms to compare</h3><p>Use the compare checkboxes in the directory, or add firms above. Your selection is saved in this browser.</p></div>';bind();return}
  const rows=[["Verification status",f=>f.verification.status],["Market",f=>f.markets.length?f.markets.join(", "):f.marketHint+" (unverified)"],["Jurisdiction",f=>f.jurisdiction||"Not yet verified"],["Years operating",f=>f.yearsOperating||"—"],["Assets",f=>f.assets.length?f.assets.join(", "):"Not yet verified"],["Platforms",f=>f.platforms.length?f.platforms.join(", "):"Not yet verified"],["Max allocation",f=>f.maxAllocation?money(f.maxAllocation):"Not yet verified"],["Promotion",f=>f.promotion||"No verified offer"],["Reviews",f=>"No verified reviews yet"],["Official site",f=>f.officialSite||"Fictional — none"]];
  el.innerHTML=picker+'<div class="table-wrap"><table class="data"><thead><tr><th>Field</th>'+firms.map(f=>'<th>'+esc(f.name)+' <button class="btn btn-sm" type="button" data-remove="'+esc(f.slug)+'">Remove</button></th>').join("")+"</tr></thead><tbody>"+
   rows.map(r=>{const vals=firms.map(r[1]);const same=vals.every(v=>String(v)===String(vals[0]));return '<tr data-same="'+same+'"><td><b>'+esc(r[0])+"</b></td>"+vals.map(v=>"<td>"+esc(v)+"</td>").join("")+"</tr>"}).join("")+"</tbody></table></div>"+
   '<p class="muted small">Missing means not yet verified. “Not applicable” is used only where a field cannot apply. Firm comparison is separate from plan comparison on the challenges page.</p>';bind();}
 function bind(){const add=$("#cmp-add");if(add)add.addEventListener("change",()=>{if(!add.value)return;if(selected.length>=4){toast("Compare holds up to 4 firms.");return}if(!selected.includes(add.value))selected.push(add.value);store.set("compare",selected);renderTray();draw()});
  $$("[data-remove]").forEach(b=>b.addEventListener("click",()=>{selected=selected.filter(s=>s!==b.dataset.remove);store.set("compare",selected);renderTray();draw()}));
  const diff=$("#cmp-diff");if(diff)diff.addEventListener("change",()=>{$$("#compare-out tr[data-same='true']").forEach(tr=>tr.style.display=diff.checked?"none":"")});
  const share=$("#cmp-share");if(share)share.addEventListener("click",()=>{const url=location.origin+location.pathname+"?firms="+selected.join(",");if(navigator.clipboard)navigator.clipboard.writeText(url).then(()=>toast("Share link copied")).catch(()=>toast(url));else toast(url)});}
 draw();}
/* calculators */
function initCalcs(){$$("[data-calc]").forEach(form=>{const kind=form.dataset.calc;const out=$("[data-calc-out]",form.parentElement)||$("#calc-out");
 form.addEventListener("submit",e=>{e.preventDefault();const data={};$$("input,select",form).forEach(i=>data[i.name]=i.value);
  const r=CALC[kind](data);if(!out)return;
  if(r.error){out.innerHTML='<div class="notice" role="alert">'+esc(r.error)+"</div>";return}
  out.innerHTML='<div class="card"><h3>Result</h3>'+Object.keys(r).map(k=>'<p><b>'+esc(k.replace(/([A-Z])/g," $1"))+':</b> '+(typeof r[k]==="boolean"?(r[k]?"Yes — within limit":"No — exceeds limit"):typeof r[k]==="number"?(Math.abs(r[k])>=100?money(r[k],data.currency):r[k].toFixed(4).replace(/0+$/,"").replace(/\.$/,"")):esc(r[k]))+"</p>").join("")+
  '<p class="muted small">Check the formula and worked example on this page. Inputs are yours; Funded Case does not verify them against any firm.</p></div>';});});}
/* journal + payout tracker */
function initJournal(){const form=$("#journal-form");if(!form)return;const list=()=>store.get("journal",[]);
 function draw(){const rows=list();const el=$("#journal-out");if(!el)return;const wins=rows.filter(r=>r.pnl>0),losses=rows.filter(r=>r.pnl<0);
  const grossWin=wins.reduce((a,r)=>a+r.pnl,0),grossLoss=Math.abs(losses.reduce((a,r)=>a+r.pnl,0));
  el.innerHTML=rows.length?'<p><b>'+rows.length+'</b> trades · Win rate <b>'+(rows.length?Math.round(wins.length/rows.length*100):0)+'%</b> · Profit factor <b>'+(grossLoss?(grossWin/grossLoss).toFixed(2):"—")+'</b> · Net <b>'+money(rows.reduce((a,r)=>a+r.pnl,0))+'</b></p>'+
   '<div class="table-wrap"><table class="data"><thead><tr><th>Date</th><th>Symbol</th><th>Result</th><th>Note</th></tr></thead><tbody>'+rows.map(r=>"<tr><td>"+esc(r.date)+"</td><td>"+esc(r.symbol)+"</td><td>"+money(r.pnl)+"</td><td>"+esc(r.note)+"</td></tr>").join("")+"</tbody></table></div>"+
   '<p><button class="btn btn-sm" type="button" id="journal-csv">Export CSV</button></p>'
   :'<div class="card empty">No journal entries yet in this browser. Add your first trade above.</div>';
  const csv=$("#journal-csv");if(csv)csv.addEventListener("click",()=>{const text="date,symbol,pnl,note\n"+rows.map(r=>[r.date,r.symbol,r.pnl,JSON.stringify(r.note)].join(",")).join("\n");
   const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([text],{type:"text/csv"}));a.download="funded-case-journal.csv";a.click();});}
 form.addEventListener("submit",e=>{e.preventDefault();const pnl=num($("#j-pnl").value);if(isNaN(pnl)){toast("Enter a numeric result, positive or negative.");return}
  const rows=list();rows.push({date:$("#j-date").value||new Date().toISOString().slice(0,10),symbol:$("#j-symbol").value.trim()||"—",pnl:pnl,note:$("#j-note").value.trim()});store.set("journal",rows);form.reset();draw();toast("Journal entry saved in this browser")});draw();}
function initPayoutTracker(){const form=$("#payout-form");if(!form)return;const list=()=>store.get("payouts",[]);
 function draw(){const rows=list();const el=$("#payout-out");if(!el)return;
  el.innerHTML=rows.length?'<div class="table-wrap"><table class="data"><thead><tr><th>Requested</th><th>Firm (your record)</th><th>Amount</th><th>Status</th></tr></thead><tbody>'+
   rows.map(r=>"<tr><td>"+esc(r.date)+"</td><td>"+esc(r.firm)+"</td><td>"+money(r.amount,r.currency)+"</td><td>"+esc(r.status)+"</td></tr>").join("")+"</tbody></table></div>"
   :'<div class="card empty">No payout requests recorded yet in this browser.</div>';}
 form.addEventListener("submit",e=>{e.preventDefault();const amt=num($("#p-amount").value);if(!(amt>0)){toast("Enter an amount above zero.");return}
  const rows=list();rows.push({date:$("#p-date").value||new Date().toISOString().slice(0,10),firm:$("#p-firm").value.trim(),amount:amt,currency:$("#p-currency").value,status:$("#p-status").value});store.set("payouts",rows);form.reset();draw();toast("Payout record saved in this browser")});draw();}
/* matcher */
function initMatcher(){const form=$("#match-form");if(!form)return;form.addEventListener("submit",e=>{e.preventDefault();
 const market=$("#m-market").value,steps=$("#m-steps").value,maxFee=num($("#m-budget").value),minSize=num($("#m-size").value);
 let list=PLANS.filter(p=>(!market||p.market===market)&&(steps===""||p.steps===parseInt(steps,10))&&(!maxFee||p.fee<=maxFee)&&(!minSize||p.size>=minSize));
 list=list.slice(0,6);const out=$("#match-out");
 out.innerHTML='<h2>Shortlist from the fictional demo dataset</h2><p class="muted">Rule-based matcher — not AI, not a recommendation. It filters fictional plans by the preferences you entered and explains each match. Commission never affects order. Real firms join this matcher only after their plans are verified.</p>'+
  (list.length?'<div id="match-plans"></div>':'<div class="card empty">No fictional plans match all of those preferences. Loosen the budget or size and try again.</div>');
 if(list.length)renderPlanTable($("#match-plans"),list);});}
/* cases */
function initCases(){const form=$("#case-form");const track=$("#case-track-form");
 if(form)form.addEventListener("submit",e=>{e.preventDefault();
  if(!$("#case-consent-contact").checked){toast("Please confirm whether we may contact the firm in this demo.");return}
  const ref="FC-DEMO-"+Math.floor(1000+Math.random()*9000);
  const cases=store.get("cases",[]);cases.push({ref:ref,firm:$("#case-firm").value,category:$("#case-category").value,stage:0,amount:num($("#case-amount").value)||0,currency:$("#case-currency").value,opened:new Date().toISOString().slice(0,10),deadline:"Set after screening (demo)",summary:"Your local demo case. Nothing was sent anywhere."});
  store.set("cases",cases);const out=$("#case-out");out.innerHTML='<div class="notice"><b>Demo case created:</b> '+esc(ref)+'. Saved only in this browser. In production this reference would be server-generated and tied to your authenticated account — never look cases up by a predictable ID alone. <a href="cases.html?ref='+esc(ref)+'">Track it</a></div>';form.reset();});
 function showCase(ref){const out=$("#case-track-out");if(!out)return;const all=D.DEMO_CASES.concat(store.get("cases",[]));const c=all.find(x=>x.ref.toLowerCase()===String(ref||"").toLowerCase());
  if(!c){out.innerHTML='<div class="card empty">No demo case with that reference in this browser. Try FC-DEMO-1001.</div>';return}
  out.innerHTML='<div class="card"><h3>'+esc(c.ref)+' · '+esc(c.firm)+'</h3><p class="muted">'+esc(c.category)+' · '+money(c.amount,c.currency)+' · opened '+esc(c.opened)+' · firm reply deadline: '+esc(c.deadline)+'</p><p>'+esc(c.summary)+'</p>'+
   '<ol class="timeline">'+D.CASE_STAGES.map((s,i)=>'<li class="'+(i<=c.stage?"done":"")+'"><b>'+esc(s)+'</b>'+(i===c.stage?' <span class="badge gold">Current stage</span>':"")+"</li>").join("")+"</ol>"+
   '<p class="muted small">Non-response by a firm does not by itself prove wrongdoing. Outcomes are never guaranteed. You may request a correction or appeal a closure in the production workflow; in this demo, note it in your chronology.</p></div>';}
 if(track)track.addEventListener("submit",e=>{e.preventDefault();showCase($("#case-ref").value.trim())});
 if(params.get("ref")){const i=$("#case-ref");if(i)i.value=params.get("ref");showCase(params.get("ref"));}
 const demo=$("#demo-cases");if(demo)demo.innerHTML=D.DEMO_CASES.map(c=>'<div class="card"><span class="badge amber">Fictional demo summary</span><h3 style="margin-top:8px">'+esc(c.ref)+' · '+esc(c.firm)+'</h3><p class="muted">'+esc(c.summary)+'</p><p class="small">Stage: <b>'+esc(D.CASE_STAGES[c.stage])+'</b> · <a href="cases.html?ref='+esc(c.ref)+'">View timeline</a></p></div>').join("");}
/* generic demo forms, newsletter, auth modal, portal */
function initForms(){$$("[data-demo-form]").forEach(f=>f.addEventListener("submit",e=>{e.preventDefault();const out=$("[data-form-out]",f.parentElement);
  const msg=f.dataset.demoForm;if(out)out.innerHTML='<div class="notice" role="status">'+esc(msg)+"</div>";toast("Demo only — nothing was sent");f.reset();}));
 const modal=$("#auth-modal");let lastFocus=null;
 $$("[data-auth]").forEach(b=>b.addEventListener("click",()=>{if(!modal)return;lastFocus=document.activeElement;modal.classList.add("open");const i=$("#auth-name");if(i)i.focus()}));
 if(modal){modal.addEventListener("click",e=>{if(e.target===modal){modal.classList.remove("open");if(lastFocus)lastFocus.focus()}});
  document.addEventListener("keydown",e=>{if(e.key==="Escape"&&modal.classList.contains("open")){modal.classList.remove("open");if(lastFocus)lastFocus.focus()}});
  const f=$("#auth-form");if(f)f.addEventListener("submit",e=>{e.preventDefault();store.set("demoUser",{name:$("#auth-name").value.trim(),role:"trader"});modal.classList.remove("open");toast("Demo account created in this browser. Opening demo portals…");setTimeout(()=>location.href="demo-portals.html",600)});}}
function initPortal(){const el=$("#portal-session");if(!el)return;const s=store.get("portalSession",null);
 el.innerHTML=s?'<span class="badge gold">Demo session</span> Signed in as <b>'+esc(s.role)+'</b> (simulated, this browser only) · <a href="demo-portals.html">Switch portal</a> · <button class="btn btn-sm" type="button" id="portal-logout">Log out of demo</button>'
 :'<span class="badge amber">No demo session</span> <a href="demo-portals.html">Choose a demo portal</a>';
 const lo=$("#portal-logout");if(lo)lo.addEventListener("click",()=>{store.set("portalSession",null);toast("Demo session cleared");initPortal()});
 $$("[data-enter-portal]").forEach(b=>b.addEventListener("click",()=>{store.set("portalSession",{role:b.dataset.enterPortal,started:new Date().toISOString()});location.href=b.dataset.href;}));}
function initFavourites(){const el=$("#fav-table");if(!el)return;const list=D.REAL_FIRMS.concat(D.fixtureFirms()).filter(f=>favs().includes(f.slug));
 renderFirmTable(el,list);if(!list.length)el.innerHTML='<div class="card empty"><h3>No favourites yet</h3><p>Save firms from the directory and they will appear here, in this browser only.</p><a class="btn btn-gold" href="firms.html">Browse firms</a></div>';}
function initArticle(){const el=$("#article");if(!el)return;const a=D.ARTICLES.find(x=>x.slug===params.get("slug"))||D.ARTICLES[0];
 const words=a.body.join(" ").split(/\s+/).length;
 el.innerHTML='<p class="eyebrow">'+esc(a.topic)+'</p><h1>'+esc(a.title)+'</h1><p class="muted">'+esc(a.date)+' · '+Math.max(1,Math.round(words/200))+' min read · Funded Case editorial (original content)</p>'+
 '<img class="hero-img" src="assets/images/'+esc(a.img)+'.webp" alt="" width="1920" height="1280" loading="lazy">'+
 a.body.map(p=>"<p>"+esc(p)+"</p>").join("")+
 '<h2>Related reading</h2><div class="grid g3">'+D.ARTICLES.filter(x=>x.slug!==a.slug).slice(0,3).map(x=>'<div class="card"><span class="badge">'+esc(x.topic)+'</span><h3 style="margin-top:8px"><a href="article.html?slug='+esc(x.slug)+'">'+esc(x.title)+"</a></h3></div>").join("")+"</div>";}
function initChallengeDetail(){const el=$("#challenge-detail");if(!el)return;const plan=PLANS.find(x=>x.id===params.get("plan"))||PLANS[0];
 el.innerHTML='<p class="eyebrow">Challenge detail · fictional demo plan</p><h1>'+esc(plan.firmName)+' — '+esc(plan.name)+'</h1>'+
 '<div class="demo-banner">Fictional plan for layout testing. No real purchase link exists. Real challenge pages show verified pricing, phases, funding conditions, restrictions, add-ons, refund terms and official purchase links with disclosure.</div>'+
 '<div class="grid g2"><div class="card"><h2>Pricing & phases</h2>'+[["Fee",money(plan.fee,plan.currency)],["Billing",plan.billing],["Activation fee",money(plan.activationFee,plan.currency)],["Reset fee",money(plan.resetFee,plan.currency)],["Account size",money(plan.size,plan.currency)],["Steps",plan.steps===0?"Instant":plan.steps],["Profit targets",plan.targets.length?plan.targets.join("% / ")+"%":"—"],["Minimum days",plan.minDays]].map(r=>'<p><b>'+esc(r[0])+':</b> '+esc(r[1])+'</p>').join("")+'</div>'+
 '<div class="card"><h2>Rules & payout</h2>'+[["Daily loss",plan.dailyLossPct+"%"],["Max loss",plan.maxLossPct+"% ("+plan.drawdownType+")"],["Leverage / contracts",plan.leverageOrContracts],["Profit split",plan.profitSplitPct+"%"],["First payout",plan.firstPayoutDays+" days"],["Payout cycle","Every "+plan.payoutCycleDays+" days"],["News",plan.news],["EA",plan.ea],["Weekend",plan.weekend],["Consistency",plan.consistency]].map(r=>'<p><b>'+esc(r[0])+':</b> '+esc(r[1])+'</p>').join("")+'</div></div>'+
 '<p style="margin-top:16px"><a class="btn btn-gold" href="challenges.html">Back to challenges</a> <a class="btn" href="compare.html">Compare firms</a></p>';}
document.addEventListener("DOMContentLoaded",()=>{initChallengeDetail();initTheme();initNav();initSearch();renderTray();initHomeTabs();initDirectory();initChallenges();initProfile();initCompare();initCalcs();initJournal();initPayoutTracker();initMatcher();initCases();initForms();initPortal();initFavourites();initArticle();});
})();
