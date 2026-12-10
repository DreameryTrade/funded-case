/* Funded Case V2 data layer.
   REAL directory: names + official domains carried from V1 only. Every other
   material field is explicitly unverified — V1 illustrative scores, review
   counts, fees, rules, quotes and case outcomes were REMOVED, not copied.
   FIXTURE dataset: fully fictional firms/plans for layout + interaction
   testing, isolated behind ?demo=fixtures / sandbox.html, noindex. */
(function(){
"use strict";
const SRC=(status,note)=>({status:status,sourceUrl:null,sourceType:"not yet researched",checkedAt:null,note:note||"Data not yet verified against the firm's official terms."});
const real=(slug,name,site,marketHint)=>({id:"firm-"+slug,slug:slug,name:name,monogram:name.replace(/[^A-Za-z0-9]/g,"").slice(0,2).toUpperCase(),
  officialSite:site,marketHint:marketHint,markets:[],jurisdiction:null,yearsOperating:null,assets:[],platforms:[],
  maxAllocation:null,promotion:null,rating:null,reviewCount:0,addedAt:"2026-12-09",
  verification:SRC("unverified"),fieldStatus:{markets:"unverified",jurisdiction:"unverified",platforms:"unverified",allocation:"unverified",promotion:"unverified",rating:"not applicable — no verified reviews yet"}});
const REAL_FIRMS=[
 real("ftmo","FTMO","https://ftmo.com","Forex/CFD"),
 real("the5ers","The5ers","https://the5ers.com","Forex/CFD"),
 real("e8-markets","E8 Markets","https://e8markets.com","Forex/CFD"),
 real("fundednext","FundedNext","https://fundednext.com","Forex/CFD"),
 real("funding-pips","Funding Pips","https://fundingpips.com","Forex/CFD"),
 real("topstep","TopStep","https://topstep.com","Futures"),
 real("alpha-capital","Alpha Capital Group","https://alphacapitalgroup.uk","Forex/CFD"),
 real("seacrestfunded","SeacrestFunded","https://seacrestfunded.com","Forex/CFD")
];
/* ---- fictional fixture generator (deterministic) ---- */
const FN=["Aurora","Beacon","Cobalt","Delta","Ember","Falcon","Granite","Harbour","Ion","Juniper","Kite","Lumen","Meridian","Northgate","Onyx","Pinnacle","Quartz","Ridgeline","Solace","Tundra","Umbra","Vector","Willow","Xenon","Yield","Zenith","Atlas","Boreal","Cinder","Drift"];
const MARKETS=["Forex/CFD","Futures","Crypto","Perpetuals"];
const PLATFORMS={"Forex/CFD":["MT5","cTrader","DXtrade"],"Futures":["Tradovate","NinjaTrader","Project X"],"Crypto":["Custom web","MT5"],"Perpetuals":["Custom web","TradingView"]};
function fixtureFirms(){
 return FN.map((n,i)=>{const market=MARKETS[i%4];return{id:"fx-"+i,slug:"fixture-"+n.toLowerCase(),name:n+" Capital (fictional)",monogram:n.slice(0,2).toUpperCase(),
  officialSite:null,marketHint:market,markets:[market],jurisdiction:["UAE (fictional)","UK (fictional)","Cyprus (fictional)","USA (fictional)"][i%4],
  yearsOperating:(i%9)+1,assets:market==="Futures"?["ES","NQ","CL"]:market==="Crypto"?["BTC","ETH"]:market==="Perpetuals"?["BTC-PERP","ETH-PERP"]:["FX","Gold","Indices"],
  platforms:PLATFORMS[market],maxAllocation:100000+ (i%10)*100000,promotion:i%3===0?"Demo offer — fictional":null,
  rating:null,reviewCount:0,addedAt:"2026-12-0"+((i%9)+1),verification:SRC("demo","Fictional fixture record. Not a real firm."),
  fieldStatus:{all:"demo"}};});
}
function fixturePlans(){
 const firms=fixtureFirms();const plans=[];let id=0;
 for(let i=0;i<100;i++){const f=firms[i%30];const steps=[0,1,2,2,3][i%5];const size=[5000,10000,25000,50000,100000,200000][i%6];
  plans.push({id:"plan-"+(id++),firmId:f.id,firmName:f.name,firmSlug:f.slug,market:f.markets[0],
   name:(steps===0?"Instant Demo":steps+"-Step Demo")+" "+(size/1000)+"K",size:size,currency:"USD",steps:steps,
   targets:steps===0?[]:Array.from({length:steps},(_,s)=>8-s*2),dailyLossPct:3+(i%3),maxLossPct:6+(i%5),
   drawdownType:["Static","Trailing (end of day)","Trailing (intraday)"][i%3],
   leverageOrContracts:f.markets[0]==="Futures"?((i%8)+2)+" contracts max":"1:"+(20+(i%5)*10),
   profitSplitPct:70+(i%4)*10,firstPayoutDays:7+(i%4)*7,payoutCycleDays:[7,14,14,30][i%4],
   fee:49+((i*37)%850),billing:"One-time (fictional)",activationFee:i%4===0?0:25,resetFee:Math.round((49+((i*37)%850))*.6),
   news:i%2?"Allowed (fictional)":"Restricted (fictional)",ea:i%3?"Allowed (fictional)":"Not allowed (fictional)",
   weekend:i%2?"Holding allowed (fictional)":"Close before weekend (fictional)",consistency:i%3?"40% rule (fictional)":"None stated (fictional)",
   minDays:i%4,source:SRC("demo","Fictional fixture plan.")});}
 return plans;
}
const CASE_STAGES=["Submitted","Initial screening","More information required","Under review","Firm contacted","Waiting for firm","Firm responded","Facilitation in progress","Resolved","Partially resolved","Unresolved","Closed — out of scope","Withdrawn"];
const DEMO_CASES=[
 {ref:"FC-DEMO-1001",firm:"Aurora Capital (fictional)",category:"Payout delayed",stage:5,amount:2400,currency:"USD",opened:"2026-11-28",deadline:"2026-12-16",summary:"Fictional demo summary: trader reported a delayed payout; firm reply deadline is running. No conclusion drawn."},
 {ref:"FC-DEMO-1002",firm:"Beacon Capital (fictional)",category:"Rule interpretation",stage:7,amount:1150,currency:"USD",opened:"2026-11-20",deadline:"2026-12-12",summary:"Fictional demo summary: disagreement about a consistency rule; facilitation in progress."},
 {ref:"FC-DEMO-1003",firm:"Cobalt Capital (fictional)",category:"Account closed",stage:9,amount:860,currency:"USD",opened:"2026-11-02",deadline:"—",summary:"Fictional demo summary: closed as partially resolved in this synthetic example."}];
const ARTICLES=[
 {slug:"understand-drawdown",title:"Drawdown, explained without the jargon",topic:"Rules",img:"guide-rules",date:"2026-12-09",body:["Drawdown is the distance your account is allowed to fall before a rule is breached. The calculation method matters more than the headline percentage: a static limit is fixed to your starting balance, while a trailing limit follows your highest point and can tighten as you profit.","Before buying any evaluation, write down three numbers: the daily loss limit and when it resets, the maximum loss limit and how it is calculated, and whether open (floating) profit counts toward the trailing high-water mark. If a firm cannot state those clearly in its terms, treat that as information in itself.","Worked example: on a $50,000 account with a 5% daily limit, your daily floor is $2,500 below the reference balance for that day. With a 10% static maximum, the account must never fall below $45,000. With a 10% trailing maximum that follows equity highs, a rise to $54,000 moves the floor to $48,600 — profits can make the rule stricter, not looser."]},
 {slug:"payout-process",title:"How prop firm payouts actually work",topic:"Payouts",img:"guide-payout",date:"2026-12-09",body:["A payout is not one event, it is a chain: eligibility window, minimum amount, identity checks, method availability, processing time and bank or network settlement. Delays can happen at any link, and the fix depends on which link is stuck.","Keep your own records from day one: evaluation invoice, funded account confirmation, payout request timestamp, the firm's stated processing window, and every support reply. If a payout stalls, that chronology is the difference between a vague complaint and a case a third party can actually review.","Funded Case never guarantees a payout. What structured support can do is make sure both sides state their position clearly, against the terms that were in force, with deadlines that are visible to everyone."]},
 {slug:"compare-before-you-buy",title:"Compare before you buy: the numbers that matter",topic:"Guides",img:"guide-compare",date:"2026-12-09",body:["The cheapest evaluation fee is rarely the cheapest route to a payout. Compare the full cost of the likely journey: fee, activation, resets, add-ons, data fees for futures, and the profit split you actually keep.","Then compare the rules that end accounts: daily and maximum loss calculation, consistency requirements, minimum trading days, news and weekend restrictions, and prohibited strategies. Two plans with identical fees can have very different survival odds.","Finally, check the exit: first payout timing, payout cycle, minimum withdrawal, methods and country restrictions. A generous split means little if the first payout is months away or your country cannot receive it."]},
 {slug:"challenge-mistakes",title:"Five mistakes that end evaluations early",topic:"Education",img:"tools",date:"2026-12-09",body:["Most failed evaluations do not fail on strategy. They fail on arithmetic: oversizing after a loss, forgetting the daily reset time, or trading a news release the rules exclude.","Set a personal daily stop well inside the firm's limit, size positions from the loss limit rather than from confidence, and read the prohibited-strategy list before your first trade, not after a warning.","Treat the evaluation as a risk-management exam with a profit target attached. Passing slowly with the account intact beats sprinting into a drawdown breach."]},
 {slug:"futures-vs-forex",title:"Futures vs Forex/CFD evaluations: different instruments, different rules",topic:"Markets",img:"firms",date:"2026-12-09",body:["Futures evaluations trade exchange contracts with contract sizes, tick values, margin and data fees. Forex/CFD evaluations trade leveraged contracts priced by the provider, with spreads and swaps. The vocabulary overlaps; the mechanics do not.","That is why Funded Case keeps market hubs separate. A futures plan should be compared on contracts, trailing threshold and activation/data fees. A Forex/CFD plan should be compared on leverage by asset class, spread/commission model and swap policy.","Never copy a position-size formula from one market to the other without replacing pip value with the correct tick or contract value for the instrument you are trading."]},
 {slug:"evidence-checklist",title:"The evidence checklist for a payout dispute",topic:"Case support",img:"payout",date:"2026-12-09",body:["If you ever need to dispute a payout decision, the strongest file is boring: invoice, terms version at purchase, account statements, payout request, the firm's stated reason, and a dated chronology of every message.","Screenshots help, exports help more. Keep originals, note time zones, and do not edit images. Redact passwords and unrelated personal data before sharing anything with a third party.","A clear file does not guarantee an outcome. It does guarantee that your case can be assessed on facts rather than recollection — which is the entire point of structured case support."]}];
window.FC2={REAL_FIRMS:REAL_FIRMS,fixtureFirms:fixtureFirms,fixturePlans:fixturePlans,CASE_STAGES:CASE_STAGES,DEMO_CASES:DEMO_CASES,ARTICLES:ARTICLES,
 TOOLS:[
  {slug:"drawdown",name:"Drawdown calculator",desc:"Daily and maximum loss floors for any account size."},
  {slug:"profit-split",name:"Profit split calculator",desc:"Your share, the firm's share and net payout."},
  {slug:"challenge-fee",name:"Challenge fee calculator",desc:"True cost with resets, activation and add-ons."},
  {slug:"position-size",name:"Position size calculator",desc:"Size from risk amount and stop distance — you supply pip/tick value."},
  {slug:"margin",name:"Margin calculator",desc:"Required margin from notional and leverage."},
  {slug:"risk-reward",name:"Risk / reward calculator",desc:"Reward-to-risk and break-even win rate."},
  {slug:"compounding",name:"Compounding scenario",desc:"Illustrative growth scenarios, not a forecast."},
  {slug:"challenge-planner",name:"Challenge planner",desc:"Daily target needed to reach a profit goal in N days."},
  {slug:"rule-checker",name:"Rule checker",desc:"Check a planned trade against stated limits you enter."},
  {slug:"journal",name:"Trading journal",desc:"Browser-local journal with win rate and profit factor."},
  {slug:"payout-tracker",name:"Payout tracker",desc:"Browser-local record of your own payout requests."}]};
})();
