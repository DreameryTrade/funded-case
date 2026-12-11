#!/usr/bin/env python3
"""Funded Case V2 static generator. Run: python3 build.py
Generates all HTML pages with relative paths (works at root and /funded-case/).
Shared CSS/JS/data live in assets/. Demo data is fictional/local only."""
import os, html
ROOT=os.path.dirname(os.path.abspath(__file__))
NAV=[("Home","index.html"),("Firms","firms.html"),("Offers","offers.html"),("Challenges","challenges.html"),
("Rankings","rankings.html"),("Tools","tools.html"),("Reviews","reviews.html"),("Rules","rules.html"),
("Spreads","spreads.html"),("Payouts","payouts.html"),("Cases","cases.html")]
MEGA=[("Discover",[("All firms","firms.html"),("Challenges","challenges.html"),("Offers","offers.html"),("Compare","compare.html"),("Matcher","match.html"),("Categories","categories.html"),("Favourites","favourites.html")]),
("Tools",[("Tools hub","tools.html"),("Drawdown calculator","tools-drawdown.html"),("Position size","tools-position-size.html"),("Margin calculator","tools-margin.html"),("Journal","tools-journal.html"),("Payout tracker","tools-payout-tracker.html")]),
("Insights",[("Insights hub","insights.html"),("Guides","guides.html"),("Methodology","methodology.html"),("Rules matrix","rules.html"),("Spreads","spreads.html"),("Payouts","payouts.html")]),
("Support",[("Payout case support","cases.html"),("Help / FAQ","faq.html"),("How it works","how-it-works.html"),("Corrections & appeals","corrections.html"),("Contact (demo)","contact.html"),("Demo portals","demo-portals.html")]),
("Business",[("For firms","for-firms.html"),("Claim your listing (demo)","claim.html"),("Partnership enquiry (demo)","partnership.html"),("Listing standards","listing-standards.html"),("Review standards","review-standards.html")])]
FOOT=[("Explore",[("All firms","firms.html"),("Challenges","challenges.html"),("Compare","compare.html"),("Categories","categories.html"),("Matcher","match.html")]),
("Offers & rankings",[("Offers","offers.html"),("Rankings","rankings.html"),("Favourites","favourites.html"),("Reviews","reviews.html")]),
("Payouts & cases",[("Payouts","payouts.html"),("Case support","cases.html"),("Rules","rules.html"),("Spreads","spreads.html")]),
("Tools & insights",[("Tools","tools.html"),("Insights","insights.html"),("Guides","guides.html"),("Methodology","methodology.html")]),
("Company & business",[("About","about.html"),("How it works","how-it-works.html"),("For firms","for-firms.html"),("Demo portals","demo-portals.html"),("Sitemap","sitemap.html")])]
def esc(s): return html.escape(str(s),quote=True)
ICONS={
"search":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
"sun":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
"menu":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
"home":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>',
"compass":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/></svg>',
"scale":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v18M5 21h14M12 6 6 6m6 0 6 0M6 6l-2.5 6a3.5 3.5 0 0 0 5 0L6 6Zm12 0-2.5 6a3.5 3.5 0 0 0 5 0L18 6Z"/></svg>',
"case":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg>',
"user":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 5-5.5 8-5.5s6.5 1.5 8 5.5"/></svg>',
"dot":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3" fill="currentColor" stroke="none"/></svg>'}
def icon(n): return ICONS.get(n,ICONS["dot"])
def header(active="",prefix=""):
    nav="".join(f'<a href="{prefix}{href}" class="{"active" if label==active else ""}">{label}</a>' for label,href in NAV)
    mega="".join("<div><h4>"+g+"</h4>"+"".join(f'<a href="{prefix}{h}">{l}</a>' for l,h in items)+"</div>" for g,items in MEGA)
    return f'''<header class="site"><div class="announce" id="announcement-bar" hidden></div><div class="wrap upper">
<a class="logo" href="{prefix}index.html" aria-label="Funded Case home"><img class="logo-dark" src="{prefix}assets/logo-dark.png" alt="FundedCase — Prop Firm Reviews | Buy Prop Firm Accounts" width="1824" height="412"><img class="logo-light" src="{prefix}assets/logo.png" alt="" width="1824" height="412"></a>
<div class="gsearch"><input id="global-search" type="search" placeholder="Search firms, tools, guides…" aria-label="Search Funded Case"><div class="search-results" id="search-results"></div></div>
<nav class="market-sel" aria-label="Market"><a href="{prefix}forex.html">Forex</a><a href="{prefix}futures.html">Futures</a><a href="{prefix}crypto.html">Crypto</a><a href="{prefix}perpetuals.html">Perps</a></nav>
<button class="icon-btn" id="search-btn" type="button" aria-label="Open search" title="Search">{icon("search")}</button>
<button class="icon-btn theme-btn" id="theme-toggle" type="button" aria-label="Switch colour theme" title="Theme"><span class="theme-icon icon-sun">{icon("sun")}</span><span class="theme-icon icon-moon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8Z"/></svg></span></button>
<button class="btn btn-signin" type="button" data-auth>Sign in</button>
<button class="btn btn-gold" type="button" data-auth>Create demo account</button>
<button class="icon-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="mega" aria-label="Open menu" title="Menu">{icon("menu")}</button>
</div><div class="lower"><div class="wrap lower-in">{nav}<a href="{prefix}demo-portals.html">Demo portals</a></div></div>
<div class="mega" id="mega"><div class="wrap mega-grid">{mega}</div></div><div class="ticker" aria-label="Market ticker"><div class="ticker-track" id="ticker-track"></div></div></header>'''
def footer(prefix=""):
    cols="".join("<div><h4>"+g+"</h4>"+"".join(f'<a href="{prefix}{h}">{l}</a>' for l,h in items)+"</div>" for g,items in FOOT)
    return f'''<footer class="site"><div class="wrap foot-grid">
<div class="foot-brand"><a class="logo foot-logo" href="{prefix}index.html" aria-label="Funded Case home"><img class="logo-dark" src="{prefix}assets/logo-dark.png" alt="FundedCase" width="1824" height="412" loading="lazy"><img class="logo-light" src="{prefix}assets/logo.png" alt="" width="1824" height="412" loading="lazy"></a><p class="muted small">Find. Compare. Trade. Get Supported.<br>Independent prop firm discovery, comparison and payout-case support. Commercial partnerships never buy a better rating.</p></div>
{cols}</div>
<div class="wrap foot-bottom"><span>© 2026 Funded Case (demo build). Not a regulator, law firm or payment processor. Payouts are never guaranteed.</span>
<span><a href="{prefix}legal/privacy.html">Privacy</a> · <a href="{prefix}legal/terms.html">Terms</a> · <a href="{prefix}legal/affiliate-disclosure.html">Affiliate disclosure</a> · <a href="{prefix}cookies.html">Cookies</a> · <a href="{prefix}accessibility.html">Accessibility</a></span></div></footer>
<nav class="bottom-nav" aria-label="Mobile"><a href="{prefix}index.html">{icon("home")}<span>Home</span></a><a href="{prefix}firms.html">{icon("compass")}<span>Explore</span></a><a href="{prefix}compare.html">{icon("scale")}<span>Compare</span></a><a href="{prefix}cases.html">{icon("case")}<span>Cases</span></a><a href="{prefix}demo-portals.html">{icon("user")}<span>Account</span></a></nav>
<div class="drawer" id="plan-drawer" aria-label="Plan details"></div>
<div class="modal-back" id="auth-modal"><div class="modal" role="dialog" aria-modal="true" aria-labelledby="auth-title">
<h2 id="auth-title">Create a demo account</h2><p class="muted">Demo only. Nothing is sent to a server and no real password is collected. Your demo name is stored in this browser so portal prototypes can greet you.</p>
<form id="auth-form"><div class="field"><label for="auth-name">Display name</label><input id="auth-name" required autocomplete="name" placeholder="e.g. Alex Trader"></div>
<p><button class="btn btn-gold btn-block" type="submit">Create demo account</button></p></form>
<p class="small muted">Prefer one click? <a href="{prefix}demo-portals.html">Open the demo portal picker</a> — Trader, Partner, Support, Admin and Super Admin, no password.</p>
</div></div>'''
def page(path,title,desc,body,active="",crumb=None,noindex=False):
    prefix="../" if "/" in path else ""
    crumbs=""
    if crumb:
        crumbs='<div class="wrap crumbs"><a href="'+prefix+'index.html">Home</a> / '+esc(crumb)+"</div>"
    doc=f'''<!DOCTYPE html><html lang="en" data-theme="dark"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)} — Funded Case</title><meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex,nofollow">' if noindex else ''}
<link rel="icon" href="{prefix}assets/logo.jpg"><link rel="stylesheet" href="{prefix}assets/css/style.css">
<script>try{{var t=localStorage.getItem("fc2_theme");if(t)document.documentElement.dataset.theme=JSON.parse(t)}}catch(e){{}}</script>
</head><body>{header(active,prefix)}{crumbs}<main>{body}</main>{footer(prefix)}
<script src="{prefix}assets/js/data.js"></script><script src="{prefix}assets/js/app.js"></script></body></html>'''
    full=os.path.join(ROOT,path);os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,"w",encoding="utf-8").write(doc)
    return path
def img(name,alt,w=1920,h=1280,cls="",lazy=True):
    return f'<img class="{cls}" src="assets/images/{name}.webp" alt="{esc(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'
def faq(items):
    return '<div class="faq">'+"".join(f"<details><summary>{esc(q)}</summary><p class='muted'>{esc(a)}</p></details>" for q,a in items)+"</div>"
PAGES=[]
def add(*a,**k): PAGES.append(page(*a,**k))

# ---------------- homepage (master prompt section 5 order) ----------------
offer_cards="".join(f'''<div class="offer-card"><span class="badge amber">Fictional design preview</span>
<div style="display:flex;gap:10px;align-items:center"><span class="monogram">{n[:2].upper()}</span><b>{n} Capital</b></div>
<p class="muted small" style="margin:0">Demo offer layout only. No real discount, code or firm terms are claimed here. Verified offers will show terms, validity, source and disclosure.</p>
<p style="margin:0"><button class="btn btn-sm" type="button" data-copy="DEMO-{n.upper()}">Copy demo code</button> <a class="btn btn-sm" href="offers.html">Offer rules</a></p></div>'''
 for n in ["Aurora","Beacon","Cobalt","Delta","Ember","Falcon","Granite","Harbour"])
home=f'''
<section class="hero"><div class="wrap">
<p class="eyebrow">Independent prop firm marketplace</p>
<h1>Find. Compare. <span class="grad-text">Trade with Clarity.</span></h1>
<p class="lead">Discover the next generation of prop firm comparison — researched programmes, transparent rules and structured payout-case support. <b id="stat-firms">—</b> firms researched from official sources · 0 verified reviews · 0 verified offers. <a href="methodology.html">Our methodology</a></p><div class="hero-cta"><a class="btn btn-gold" href="firms.html">Explore Prop Firms →</a><a class="btn" href="cases.html">Payout-case support</a></div><nav class="segmented" aria-label="Marketplace market"><a class="active" href="forex.html">Forex</a><a href="futures.html">Futures</a><a href="crypto.html">Crypto</a><a href="perpetuals.html">Perps</a></nav><div class="hero-stats"><span class="stat"><b id="stat-firms2">—</b> firms researched</span><span class="stat"><b>13</b> case stages</span><span class="stat"><b>15</b> trader tools</span><span class="stat"><b>100%</b> independent</span></div></div></section>
<section class="section" style="padding-top:10px"><div class="wrap">
<div class="banner banner-slim">{img("campaign-banner-wide","Trading team in a cinematic black and champagne-gold office, wide banner composition",lazy=False)}
<div class="banner-in"><span class="badge gold">Payout-case support</span><h2 style="color:#fff;margin-top:8px">Payout stalled? Build a case both sides can review.</h2>
<p style="margin:0;max-width:620px">Structured intake, evidence checklist, firm reply deadline and a visible timeline. No guaranteed outcome — a fair, documented process.</p>
<p><a class="btn btn-gold" href="cases.html">Start a demo case</a> <a class="btn" href="how-it-works.html">How it works</a></p></div></div>
</div></section>
<section class="section"><div class="wrap">
<div class="tabs" id="home-tabs" role="tablist">
<button type="button" data-tab="firms" class="active">Firms</button><button type="button" data-tab="challenges">Challenges</button>
<button type="button" data-tab="offers">Offers</button><button type="button" data-tab="reviews">Reviews</button></div>
<div id="tab-firms"><div class="section-head"><div><h2>Prop firms</h2><p class="muted small">Real-brand directory. Figures publish only after verification against official terms — unknowns are shown as unknown, never filled in.</p></div>
<a class="btn btn-sm" href="firms.html">All firms</a></div><div id="home-firm-table"></div></div>
<div id="tab-challenges" hidden><div class="section-head"><div><h2>Challenges</h2><p class="muted small">Researched programmes from official firm sources, checked 10 Dec 2026.</p></div>
<a class="btn btn-sm" href="challenges.html">All challenges</a></div><div id="home-plan-table"></div></div>
<div id="tab-offers" hidden><div class="card empty"><h3>No verified offers yet</h3><p>When a firm confirms an offer in writing, it will appear here with terms, validity, eligibility, source and affiliate disclosure. Until then we show no discounts.</p><a class="btn btn-gold" href="offers.html">How offers will work</a></div></div>
<div id="tab-reviews" hidden><div class="card empty"><h3>No verified reviews yet</h3><p>Funded Case has not collected verified trader reviews, so there are no ratings to show. We do not import or invent review counts.</p><a class="btn btn-gold" href="reviews.html">Review standards</a></div></div>
</div></section>
<section class="section offers-section" style="padding-top:6px"><div class="wrap">
<div class="section-head offers-head"><div><h2>Featured offers</h2><p class="muted small">Logo tiles for researched firms. No verified discounts yet — we never invent offers on real firms.</p></div>
<a class="btn btn-sm" href="offers.html">All offers & rules</a></div>
<div class="offers-grid" id="home-offers"></div>
</div></section>
<section class="section"><div class="wrap"><div class="card" style="display:grid;grid-template-columns:1.2fr .8fr;gap:20px;align-items:center">
<div><p class="eyebrow">Signature workflow</p><h2>Payout-case support, step by step</h2>
<p class="muted">Submit the issue, attach an evidence checklist, we screen it fairly, the firm is invited to reply by a deadline, and the outcome is recorded. Non-response alone never proves wrongdoing, and no outcome is guaranteed.</p>
<p><a class="btn btn-gold" href="cases.html">Open case support</a> <a class="btn" href="cases.html?ref=FC-DEMO-1001">See a fictional timeline</a></p></div>
{img("about","Analysts reviewing documents together")}
</div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><div><h2>Insights & education</h2><p class="muted small">Original guides and market education from the Funded Case team.</p></div><a class="btn btn-sm" href="insights.html">All insights</a></div>
<div class="grid g3">
<div class="card">{img("guide-rules","Trader studying printed charts")}<h3 style="margin-top:10px"><a href="article.html?slug=understand-drawdown">Drawdown, explained without the jargon</a></h3><p class="muted small">Static vs trailing, and why the calculation method matters more than the percentage.</p></div>
<div class="card">{img("guide-payout","Phone showing a payment notification beside a laptop")}<h3 style="margin-top:10px"><a href="article.html?slug=payout-process">How prop firm payouts actually work</a></h3><p class="muted small">The full chain from eligibility to settlement, and where delays really happen.</p></div>
<div class="card">{img("guide-compare","Trader comparing options on a laptop")}<h3 style="margin-top:10px"><a href="article.html?slug=compare-before-you-buy">Compare before you buy</a></h3><p class="muted small">The numbers that matter more than the evaluation fee.</p></div>
</div></div></section>
<section class="section explore-section"><div class="wrap"><p class="eyebrow" style="text-align:center">Start with your goal</p><h2 style="text-align:center">Explore by need</h2><div class="grid g4 explore-grid">
<a class="card explore-card" href="categories.html"><span class="explore-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg></span><h3>Firm categories</h3><p class="muted small">Instant funding, news trading, EA, weekend holding and more — only where data supports a page.</p><span class="explore-arrow">Explore →</span></a>
<a class="card explore-card" href="futures.html"><span class="explore-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/><path d="m4 8 6-4 6 5 4-3"/></svg></span><h3>Futures firms</h3><p class="muted small">Contracts, tick values, trailing thresholds and data fees, in futures language.</p><span class="explore-arrow">Explore →</span></a>
<a class="card explore-card" href="demo-accounts.html"><span class="explore-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4M7 12l3-3 3 2 4-4"/></svg></span><h3>Demo accounts</h3><p class="muted small">What a free demo can and cannot tell you before you pay a fee.</p><span class="explore-arrow">Explore →</span></a>
<a class="card explore-card" href="tools.html"><span class="explore-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h.01M12 19h.01M16 19h.01"/></svg></span><h3>Trader tools</h3><p class="muted small">Drawdown, position size, margin, journal and payout tracker.</p><span class="explore-arrow">Explore →</span></a>
</div></div></section>
<section class="section"><div class="wrap"><h2>Frequently asked questions</h2>
{faq([("Which prop firm is best?","There is no single best firm. The right choice depends on your market, budget, drawdown tolerance and payout needs. Funded Case shows verified fields only and explains unknowns, rather than crowning a winner from invented scores."),
("Are the firms on this page verified?","Profiles show only fields verified against official firm sources, with source and checked date. Unknown fields stay explicitly unverified."),
("Can Funded Case guarantee my payout?","No. Case support is facilitation: structured intake, evidence review, a firm reply deadline and a documented outcome. We are not a regulator, court or law firm."),
("Why are there no discounts or review scores?","Because none have been verified yet. Showing invented discounts or review counts, even with a disclaimer, would mislead traders. Empty states are honest states.")])}
<div class="banner" style="margin-top:18px">{img("newsletter-promo","Trader receiving market insights on a phone at dusk")}
<div class="banner-in"><h2 style="color:#fff">Get the verified-data launch note</h2><p style="margin:0">Demo newsletter form — nothing is sent or stored on a server in this build.</p>
<form data-demo-form="Demo only: no email was sent or stored. In production this would use double opt-in with a privacy notice." style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px">
<input type="email" required placeholder="you@example.com" aria-label="Email address" style="height:42px;border-radius:10px;border:1px solid var(--border);padding:0 14px;min-width:240px;background:#fff;color:#111">
<button class="btn btn-gold" type="submit">Notify me (demo)</button></form><div data-form-out></div></div></div>
</div></section>'''
add("index.html","Find and Compare Prop Trading Firms","Compare prop firms, challenges, rules and payout terms, with structured payout-case support.",home,"Home")


PAGE_IMG={"firms.html":"firms","challenges.html":"challenge-explained","offers.html":"campaign-banner-offers","rankings.html":"guide-compare","reviews.html":"education-psychology","rules.html":"guide-rules","spreads.html":"market-forex-sessions","payouts.html":"payout-methods","leaderboard.html":"payout","compare.html":"guide-compare","match.html":"education-strategy","cases.html":"resolution-support","tools.html":"tools","calendar.html":"tools-calendar","insights.html":"education-strategy","guides.html":"education-journaling","categories.html":"market-forex","demo-accounts.html":"demo-account","instant-funding.html":"instant-funding","ea-trading.html":"ea-trading","news-trading.html":"strategy-news-trading","weekend-holding.html":"weekend-holding","payment-methods.html":"payout-methods","payout-methods.html":"payout-support","platforms.html":"market-perps-detail","about.html":"company-team","for-firms.html":"for-firms","partnership.html":"partner-program","claim.html":"claim-support","affiliate-program.html":"affiliate-program","referral.html":"referral-program","loyalty.html":"loyalty-program","rewards.html":"loyalty-program","careers.html":"company-team","press.html":"company-team","contact.html":"payout-support","transparency.html":"resolution-support","how-it-works.html":"challenge-explained","methodology.html":"education-risk-management","tools-drawdown.html":"tools-drawdown","tools-position-size.html":"tools-position-size","tools-compounding.html":"tools-compounding","tools-growth.html":"tools-compounding","tools-journal.html":"education-journaling","tools-payout-tracker.html":"payout-support"}
def page_banner(path,title):
    name=PAGE_IMG.get(path)
    if not name: return ""
    return f'<div class="banner banner-slim" style="margin:14px 0 18px">{img(name,title+" — Funded Case visual",1600,900)}<div class="banner-in"><span class="badge gold">Funded Case</span><h2 style="color:#fff;margin-top:8px">{esc(title)}</h2></div></div>'
def simple(path,title,desc,body,active="",crumb=None,noindex=False):
    if "</h1>" in body and path in PAGE_IMG: body=body.replace("</h1>","</h1>"+page_banner(path,title),1)
    add(path,title,desc,f'<section class="section page-section"><div class="wrap">{body}</div></section>',active,crumb or title,noindex)
def filters_firms():
    return '''<div class="filters"><div class="field"><label for="f-q">Search</label><input id="f-q" type="search" placeholder="Firm name"></div>
<div class="field"><label for="f-market">Market</label><select id="f-market"><option value="">All markets</option><option>Forex/CFD</option><option>Futures</option><option>Crypto</option><option>Perpetuals</option></select></div>
<div class="field"><label for="f-sort">Sort</label><select id="f-sort"><option value="relevance">Relevance</option><option value="az">A–Z</option><option value="new">Recently added</option></select></div>
<button class="btn" id="f-reset" type="button">Reset filters</button><span class="muted small" id="f-count"></span></div>'''
simple("firms.html","All prop firms","Directory of prop firms with verification status shown honestly.",
 f'''<h1>All prop firms</h1><p class="muted">Researched firm directory. Figures come from official firm sources with checked dates; unknown fields stay explicitly unverified, and no ratings or discounts are invented. For layout stress-testing, open the <a href="sandbox.html">fictional fixture sandbox</a> (30 synthetic firms, noindex).</p>
{filters_firms()}<div id="directory-table"></div><p><button class="btn" id="f-more" type="button">Load more</button></p>
<div class="notice">Sorting by rating, fee or allocation unlocks only when those fields are verified. Unknowns always sort last.</div>''',"Firms")
simple("sandbox.html","Fixture sandbox (fictional)","Fictional fixture dataset for layout testing.",
 f'''<div class="demo-banner"><b>Fictional fixture mode.</b> 30 synthetic firms for layout and interaction testing. Not real firms, not indexed, isolated from the real-brand directory.</div>
<h1>Fixture sandbox</h1>{filters_firms()}<div id="directory-table"></div><p><button class="btn" id="f-more" type="button">Load more</button></p>''',"Firms","Fixture sandbox",noindex=True)
for slug,title,terms in [
 ("forex","Forex / CFD prop firms","Leverage by asset class, spreads, commissions and swaps. Compare drawdown calculation and news/EA/weekend rules per plan."),
 ("futures","Futures prop firms","Exchange contracts, tick values, contract limits, trailing thresholds, activation and market-data fees. Futures leverage language is not interchangeable with Forex leverage."),
 ("crypto","Crypto prop firms","Spot/CFD crypto exposure, weekend trading, volatility limits and payout methods. Confirm instrument list and country eligibility on official terms."),
 ("perpetuals","Perpetuals prop firms","Perpetual futures with funding rates and liquidation mechanics. Compare funding treatment, margin mode and maximum leverage per plan.")]:
    simple(slug+".html",title,title+" — market hub with honest verification states.",
     f'''<h1>{title}</h1><p class="muted">{terms}</p><div class="banner" style="min-height:180px;margin-bottom:16px">{img({"forex":"market-forex","futures":"market-futures","crypto":"market-crypto","perpetuals":"market-perps"}[slug],title+" market visual",1600,900,lazy=False)}<div class="banner-in"><h2 style="color:#fff">{title}</h2><p style="margin:0">Market-specific rules and terminology, verified fields only.</p></div></div>
<div class="demo-banner">Firms below are researched from official sources; fields without an official source stay unverified. No firm is ranked here.</div>
{filters_firms()}<div id="directory-table"></div><p><button class="btn" id="f-more" type="button">Load more</button></p>
<p class="muted small">Tip: the market filter above is pre-set from the URL when you arrive from a market tab. <a href="challenges.html">Compare fictional demo plans</a> to see the full plan table working.</p>''',"Firms",title)
simple("challenges.html","Prop firm challenges","Plan-level challenge comparison on a clearly fictional demo dataset.",
 '''<h1>Prop firm challenges</h1><div class="demo-banner"><b>Researched plans:</b> programmes and list prices from official firm sources, checked 10 Dec 2026. Fields without an official source are labelled unverified. No discounts or affiliate codes are claimed; confirm current terms on the official site. Fictional layout dataset lives only in the <a href="sandbox.html">sandbox</a>.</div>
<div class="filters"><div class="field"><label for="c-q">Search</label><input id="c-q" type="search" placeholder="Firm or plan"></div>
<div class="field"><label for="c-market">Market</label><select id="c-market"><option value="">All markets</option><option>Forex/CFD</option><option>Futures</option><option>Crypto</option><option>Perpetuals</option></select></div>
<div class="field"><label for="c-steps">Steps</label><select id="c-steps"><option value="">Any</option><option value="0">Instant</option><option value="1">1-step</option><option value="2">2-step</option><option value="3">3-step</option></select></div>
<div class="field"><label for="c-minsize">Min size (USD)</label><input id="c-minsize" type="number" min="0" placeholder="50000"></div>
<div class="field"><label for="c-maxfee">Max fee (USD)</label><input id="c-maxfee" type="number" min="0" placeholder="300"></div>
<div class="field"><label for="c-sort">Sort</label><select id="c-sort"><option value="relevance">Relevance</option><option value="fee-asc">Fee: low to high</option><option value="fee-desc">Fee: high to low</option><option value="size-desc">Size: largest first</option><option value="split-desc">Profit split: highest first</option></select></div>
<button class="btn" id="c-reset" type="button">Reset</button><span class="muted small" id="c-count"></span></div>
<div id="challenge-table"></div><p><button class="btn" id="c-more" type="button">Load more plans</button></p>''',"Challenges")
simple("offers.html","Prop firm offers","Verified offers only — currently none, and we say so.",
 '''<h1>Offers</h1><div class="card empty"><h2>No verified offers yet</h2><p>Funded Case has no confirmed affiliate offers, exclusive codes or extra-account promotions at this time. We will not invent discounts attached to real firms.</p>
<p>When an offer is verified it will show: firm, exact terms, validity dates, eligibility, original vs discounted amount with currency, source, copy-code button, official destination and affiliate disclosure. Expired offers will be labelled expired, not quietly deleted.</p></div>
<h2 style="margin-top:24px">Fictional design preview</h2><p class="muted">Layout preview only, using fictional firms. The copy button works so the interaction can be tested.</p>
<div class="offers-grid">'''+offer_cards+'''</div>
<div class="notice" style="margin-top:16px">Affiliate disclosure: if Funded Case later earns commission from an official link, that will be disclosed next to the link and will never change rankings, reviews or case outcomes. See <a href="legal/affiliate-disclosure.html">affiliate disclosure</a>.</div>''',"Offers")
simple("rankings.html","Rankings & favourites","No fabricated rankings. Favourites are yours, stored locally.",
 '''<h1>Rankings</h1><div class="card empty"><h2>No rankings published yet</h2><p>Sales rankings need tracked sales. Review rankings need verified reviews. Funded Case currently has neither, so there is no leaderboard to show — and no medal table invented to fill the page.</p>
<p><a class="btn btn-gold" href="methodology.html">Ranking methodology</a> <a class="btn" href="favourites.html">Your favourites</a></p></div>
<h2 style="margin-top:24px">Recently added profiles</h2><p class="muted">Researched profiles, ordered by added date. Verification status is shown on each profile.</p>
<div id="directory-table"></div>''',"Rankings")
simple("favourites.html","Your favourite firms","Firms you saved in this browser.",
 '''<h1>Your favourite firms</h1><p class="muted">Saved locally in this browser only. There is no global vote count and favourites never affect any ranking.</p><div id="fav-table"></div>''',"Rankings","Favourites")
simple("reviews.html","Prop firm reviews","Verified reviews only — currently none collected.",
 '''<h1>Reviews</h1><div class="card empty"><h2>No verified reviews yet</h2><p>Rating distributions, dimension scores (trading conditions, customer care, payout process) and review counts appear only when real, eligible reviews exist. V1 illustrative scores and counts attached to real firms were removed in V2.</p></div>
<h2 style="margin-top:24px">How reviews will work</h2><div class="grid g3">
<div class="card"><h3>Verified experience</h3><p class="muted small">Reviewers confirm a real evaluation or funded account. Verification status is shown on every review; unverified text is never averaged into a score.</p></div>
<div class="card"><h3>Dimensions, not vibes</h3><p class="muted small">Trading conditions, customer care, platform usability and payout process are scored separately, with count thresholds before any average is displayed.</p></div>
<div class="card"><h3>Right of reply</h3><p class="muted small">Firms can respond publicly. They cannot edit, remove or pay to remove a legitimate review. See <a href="review-standards.html">review standards</a>.</p></div></div>
<h2 style="margin-top:24px">Submit a review (demo)</h2><div class="demo-banner">Demo form. Nothing is sent or published. Do not enter real account credentials or personal documents.</div>
<form data-demo-form="Demo only: your review was not sent or published. Production reviews require verified-experience checks and moderation.">
<div class="filters"><div class="field"><label for="r-firm">Firm</label><input id="r-firm" required placeholder="Firm name"></div>
<div class="field"><label for="r-rating">Overall (1–5)</label><select id="r-rating"><option>5</option><option>4</option><option>3</option><option>2</option><option>1</option></select></div>
<div class="field"><label for="r-text">Your experience</label><textarea id="r-text" required rows="3" placeholder="What happened, with dates"></textarea></div>
<button class="btn btn-gold" type="submit">Submit demo review</button></div><div data-form-out></div></form>''',"Reviews")
simple("rules.html","Prop firm rules matrix","Rule definitions and per-plan matrix states.",
 '''<h1>Rules matrix</h1><p class="muted">Definitions first, because the same label means different things at different firms. Per-plan values publish only with source terms version and checked date; the fictional plan dataset shows how the matrix will read.</p>
<div class="table-wrap"><table class="data"><thead><tr><th>Rule</th><th>What it means</th><th>What to verify</th></tr></thead><tbody>
<tr><td><b>Daily loss limit</b></td><td>Maximum loss allowed in one trading day, usually from a daily reference balance/equity.</td><td>Reset time and time zone; balance- or equity-based.</td></tr>
<tr><td><b>Maximum loss / drawdown</b></td><td>Overall loss floor. Static is fixed; trailing follows highs (end-of-day or intraday).</td><td>Trailing reference, whether it locks at starting balance.</td></tr>
<tr><td><b>Consistency rule</b></td><td>Caps how much of total profit can come from one day/trade.</td><td>Percentage, measurement window, evaluation vs funded.</td></tr>
<tr><td><b>Minimum trading days</b></td><td>Days you must trade before passing or requesting payout.</td><td>What counts as a trading day.</td></tr>
<tr><td><b>News trading</b></td><td>Restrictions around high-impact releases.</td><td>Window before/after, affected instruments, funded vs evaluation.</td></tr>
<tr><td><b>EA / automation</b></td><td>Whether expert advisors, bots and copy trading are allowed.</td><td>Third-party EA rules, latency/arbitrage prohibitions.</td></tr>
<tr><td><b>Weekend holding</b></td><td>Whether positions may stay open over the weekend.</td><td>Account types covered, gap-risk warnings.</td></tr>
<tr><td><b>Inactivity</b></td><td>Account closure after a period without trading.</td><td>Days allowed, warning process.</td></tr>
<tr><td><b>Leverage / contracts</b></td><td>Maximum exposure by asset class (Forex/CFD) or contract limit (futures).</td><td>Per-instrument values, funded vs evaluation differences.</td></tr>
</tbody></table></div>
<p style="margin-top:16px"><a class="btn btn-gold" href="challenges.html">See fictional plans with rule fields</a> <a class="btn" href="tools-rule-checker.html">Rule checker tool</a></p>''',"Rules")
simple("spreads.html","Prop firm spreads","Spread measurements only when real sampling exists.",
 '''<h1>Spreads</h1><div class="card empty"><h2>No spread measurements published yet</h2>
<p>Comparable spread data needs a defined method: market, symbol, platform, account type, sampling window, timestamp, units and whether commission is included. Funded Case has not run that sampling, so there is no table to show and no synthetic graph pretending to be measurement.</p>
<p>When sampling starts, each figure will show mean and median with its window and method, and stale data will be labelled with its date.</p></div>''',"Spreads")
simple("payouts.html","Prop firm payouts","Evidence-based payout information, separated from disputes.",
 '''<h1>Payouts</h1><p class="muted">Three different things live under this word, and Funded Case keeps them separate.</p>
<div class="grid g3">
<div class="card"><h3>Payout analytics</h3><p class="muted small">Totals, counts, average size and processing times need lawful, consented, evidence-based data with coverage and methodology. None is published yet, so there is no leaderboard and no implied guarantee.</p><span class="badge amber">No verified data yet</span></div>
<div class="card"><h3>Your payout tracker</h3><p class="muted small">Record your own requests, amounts and statuses in this browser.</p><a class="btn btn-gold btn-sm" href="tools-payout-tracker.html">Open tracker</a></div>
<div class="card"><h3>Payout disputes</h3><p class="muted small">If a payout stalls or is denied, structured case support documents both sides against the terms in force.</p><a class="btn btn-gold btn-sm" href="cases.html">Case support</a></div></div>
<div class="notice" style="margin-top:16px">Higher payout totals do not prove a firm is better; they can reflect scale. Processing-time claims need the same timeframe and market to be comparable. Eligibility always depends on the firm's rules and review.</div>''',"Payouts")

simple("firm.html","Firm profile","Prop firm profile with verification status, plans, rules, payouts and reviews.",
 '<div id="profile"></div>',"Firms","Firm profile")
simple("compare.html","Compare prop firms","Compare 2–4 firms side by side with differences highlighted.",
 '''<h1>Compare firms</h1><p class="muted">Select 2–4 firms. Your selection travels with you via the compare tray and can be shared as a URL. Plan-level comparison lives on <a href="challenges.html">challenges</a>.</p><div id="compare-out"></div>''',"Firms","Compare")
simple("match.html","Firm matcher","Rule-based guided matcher. Not AI, not a recommendation.",
 '''<h1>Guided firm matcher</h1><p class="muted">Rule-based filtering by your stated preferences — <b>not AI</b> and not financial advice. It currently runs on the fictional demo dataset; real firms join only after plan verification. Commission never affects order.</p>
<form id="match-form"><div class="filters">
<div class="field"><label for="m-market">Market</label><select id="m-market"><option value="">Any market</option><option>Forex/CFD</option><option>Futures</option><option>Crypto</option><option>Perpetuals</option></select></div>
<div class="field"><label for="m-steps">Steps</label><select id="m-steps"><option value="">Any</option><option value="0">Instant</option><option value="1">1-step</option><option value="2">2-step</option><option value="3">3-step</option></select></div>
<div class="field"><label for="m-size">Minimum account size (USD)</label><input id="m-size" type="number" min="0" placeholder="50000"></div>
<div class="field"><label for="m-budget">Maximum fee (USD)</label><input id="m-budget" type="number" min="0" placeholder="300"></div>
<button class="btn btn-gold" type="submit">Match demo plans</button></div></form><div id="match-out"></div>''',"Firms","Matcher")
stages="".join(f"<li><b>{s}</b></li>" for s in ["Submitted","Initial screening","More information required","Under review","Firm contacted","Waiting for firm","Firm responded","Facilitation in progress","Resolved","Partially resolved","Unresolved","Closed — out of scope","Withdrawn"])
simple("cases.html","Payout case support","Structured payout-case support demo with fictional firms only.",
 f'''<h1>Payout case support</h1><div class="demo-banner"><b>Demo:</b> fictional firms only, nothing is sent anywhere, no real evidence uploads. Do not enter real documents, passwords or payment details. Funded Case is facilitation only — not a regulator, court or law firm — and no payout outcome is guaranteed. Standard complaint intake carries no fee in the planned model.</div>
<div class="grid g2"><div class="card"><h2>Submit a demo case</h2>
<form id="case-form">
<div class="field"><label for="case-firm">Fictional firm</label><select id="case-firm"><option>Aurora Capital (fictional)</option><option>Beacon Capital (fictional)</option><option>Cobalt Capital (fictional)</option><option>Delta Capital (fictional)</option></select></div>
<div class="field" style="margin-top:10px"><label for="case-category">Category</label><select id="case-category"><option>Payout delayed</option><option>Payout denied</option><option>Rule interpretation</option><option>Account closed</option><option>Fee / refund dispute</option><option>Other</option></select></div>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:10px"><div class="field"><label for="case-amount">Requested payout amount</label><input id="case-amount" type="number" min="0" step="0.01" placeholder="2400"></div>
<div class="field"><label for="case-currency">Currency</label><select id="case-currency"><option>USD</option><option>EUR</option><option>GBP</option><option>AED</option></select></div>
<div class="field"><label for="case-date">Requested payout date</label><input id="case-date" type="date"></div></div>
<div class="field" style="margin-top:10px"><label for="case-reason">Firm's stated reason</label><textarea id="case-reason" rows="2" placeholder="Quote the reason given, with date"></textarea></div>
<div class="field" style="margin-top:10px"><label for="case-chronology">Chronology</label><textarea id="case-chronology" rows="4" placeholder="Dated timeline: purchase, funded, payout request, replies"></textarea></div>
<h3 style="margin-top:16px">Evidence checklist (demo — no uploads)</h3>
<div class="checks"><label><input type="checkbox"> Evaluation invoice</label><label><input type="checkbox"> Terms version at purchase</label><label><input type="checkbox"> Account statement export</label><label><input type="checkbox"> Payout request proof</label><label><input type="checkbox"> Firm replies</label></div>
<p class="small"><label><input type="checkbox" id="case-consent-contact"> I agree Funded Case may contact the firm about this case (required for facilitation)</label></p>
<p class="small"><label><input type="checkbox" id="case-consent-public"> I optionally consent to a public redacted summary after closure</label></p>
<button class="btn btn-gold" type="submit">Create demo case</button></form><div id="case-out" style="margin-top:14px"></div></div>
<div><div class="card"><h2>Track a demo case</h2>
<form id="case-track-form"><div class="filters" style="border:0;padding:0;margin:0"><div class="field"><label for="case-ref">Case reference</label><input id="case-ref" placeholder="FC-DEMO-1001"></div>
<button class="btn btn-gold" type="submit">Track</button></div></form><div id="case-track-out" style="margin-top:14px"></div></div>
<div class="card" style="margin-top:14px"><h2>The 13 stages</h2><ol class="timeline">{stages}</ol>
<p class="muted small">Firm reply deadlines, clarification requests, appeal and correction routes are shown on the case timeline. A firm not replying does not by itself prove wrongdoing.</p></div></div></div>
<h2 style="margin-top:26px">Public redacted demo summaries</h2><p class="muted">Synthetic examples, separated from private records. Real summaries publish only with consent, redaction review and a closed case.</p>
<div class="grid g3" id="demo-cases"></div>''',"Cases")
# tools
TOOLS=[("drawdown","Drawdown calculator","Daily and maximum loss floors.",[("balance","Account balance","number","50000"),("dailyPct","Daily loss %","number","5"),("maxPct","Maximum loss %","number","10")],
 "Daily limit = balance × daily%. Daily floor = balance − daily limit. Maximum limit and floor work the same way with the maximum percentage. Trailing drawdown moves the floor up as your high-water mark rises — this calculator shows the static reference; check your plan's calculation type.",
 "Balance $50,000, daily 5%, maximum 10% → daily limit $2,500 (floor $47,500), maximum limit $5,000 (floor $45,000)."),
("profit-split","Profit split calculator","Your share and net payout.",[("profit","Profit amount","number","4000"),("splitPct","Your split %","number","80"),("fees","Fees / deductions","number","0"),("currency","Currency (code)","text","USD")],
 "Your share = profit × split%. Firm share = profit − your share. Net = your share − fees you enter.","Profit $4,000 at 80% split → you $3,200, firm $800, before any fees or tax."),
("challenge-fee","Challenge fee calculator","True cost including resets.",[("fee","Evaluation fee","number","299"),("resets","Number of resets","number","1"),("resetFee","Reset fee each","number","179"),("activation","Activation fee","number","0"),("addons","Add-ons total","number","0")],
 "Total = fee + (resets × reset fee) + activation + add-ons. Futures plans may also carry monthly data fees — add them under add-ons for the period you expect.",
 "Fee $299 + one $179 reset = $478 total journey cost."),
("position-size","Position size calculator","Size from risk, never assumed pip value.",[("riskAmount","Risk amount (currency)","number","250"),("stopUnits","Stop distance (pips / ticks / points)","number","25"),("valuePerUnit","Value per unit per 1.0 size","number","10")],
 "Size = risk amount ÷ (stop distance × value per unit). You must supply the value per unit for your instrument and size unit — Funded Case never assumes a pip or tick value, because it differs by instrument, contract and account currency.",
 "Risk $250, stop 25 units, value $10 per unit per 1.0 → size = 250 ÷ 250 = 1.0."),
("margin","Margin calculator","Required margin from notional and leverage.",[("notional","Notional value","number","100000"),("leverage","Leverage (e.g. 30 for 1:30)","number","30")],
 "Margin = notional ÷ leverage. Margin is not maximum loss; gaps can exceed it depending on account terms and negative-balance policy.",
 "Notional $100,000 at 1:30 → margin $3,333.33."),
("risk-reward","Risk / reward calculator","Ratio and break-even win rate.",[("risk","Risk amount","number","100"),("reward","Reward amount","number","250")],
 "Ratio = reward ÷ risk. Break-even win rate = 100 ÷ (1 + ratio), before costs and slippage.","Risk $100 to make $250 → 2.5 ratio, break-even win rate about 28.6%."),
("compounding","Compounding scenario","Illustrative scenarios, not forecasts.",[("start","Starting amount","number","10000"),("ratePct","Growth % per period","number","2"),("periods","Periods","number","12")],
 "End = start × (1 + rate%)^periods. This is arithmetic, not a prediction. Trading returns are not smooth and drawdowns compound too.",
 "$10,000 at 2% for 12 periods → about $12,682.42, if every period were identical, which real trading never is."),
("challenge-planner","Challenge planner","Daily target to reach a goal.",[("size","Account size","number","50000"),("targetPct","Profit target %","number","8"),("days","Trading days available","number","20")],
 "Total target = size × target%. Per day = total ÷ days. Planning to the minimum daily pace leaves room for losing days; sprinting usually ends evaluations.",
 "$50,000 account, 8% target, 20 days → $4,000 total, $200 per day average."),
("rule-checker","Rule checker","Check a planned trade against limits you enter.",[("balance","Account balance","number","50000"),("dailyUsedPct","Daily loss already used %","number","2"),("plannedRiskPct","Planned trade risk %","number","1"),("dailyLimitPct","Firm daily limit %","number","5")],
 "Total used = already used + planned risk. Within limit only if total ≤ firm daily limit. This checks arithmetic against numbers you enter; it cannot read your firm's live rules.",
 "Used 2% + planned 1% = 3% of a 5% daily limit → within limit, 2% remaining.")]
simple("tools.html","Trader tools","Free calculators and browser-local journal and payout tracker.",
 '<h1>Trader tools</h1><p class="muted">Every calculator shows its formula, a worked example and validation. Nothing you enter leaves this browser.</p><div class="grid g3">'+
 "".join(f'<a class="card" href="tools-{s}.html"><h3>{n}</h3><p class="muted small">{d}</p></a>' for s,n,d,*_ in TOOLS)+
 '<a class="card" href="tools-journal.html"><h3>Trading journal</h3><p class="muted small">Browser-local journal with win rate, profit factor and CSV export.</p></a>'+
 '<a class="card" href="tools-payout-tracker.html"><h3>Payout tracker</h3><p class="muted small">Browser-local record of your own payout requests.</p></a></div>',"Tools")
for slug,name,desc,fields,formula,example in TOOLS:
    inputs="".join(f'<div class="field"><label for="in-{n}">{l}</label><input id="in-{n}" name="{n}" type="{t}" step="any" value="{v}"></div>' for n,l,t,v in fields)
    simple(f"tools-{slug}.html",name,desc,
     f'''<h1>{name}</h1><p class="muted">{desc}</p><div class="grid g2"><div class="card">
<form data-calc="{slug}"><div style="display:grid;gap:12px">{inputs}</div>
<p><button class="btn btn-gold" type="submit">Calculate</button> <button class="btn" type="button" onclick="window.print()">Print</button></p></form><div id="calc-out"></div></div>
<div class="card"><h2>Formula</h2><p class="muted">{formula}</p><h2>Worked example</h2><p class="muted">{example}</p>
<p class="small muted">Edge cases are validated: zero, negative, boundary percentages, decimals and invalid input produce an explanation, never a silent wrong answer.</p></div></div>
<p style="margin-top:16px"><a href="tools.html">All tools</a></p>''',"Tools",name)
simple("tools-journal.html","Trading journal","Browser-local trading journal with CSV export.",
 '''<h1>Trading journal</h1><p class="muted">Stored only in this browser. Export CSV any time; clearing browser data deletes it.</p>
<form id="journal-form"><div class="filters"><div class="field"><label for="j-date">Date</label><input id="j-date" type="date"></div>
<div class="field"><label for="j-symbol">Symbol</label><input id="j-symbol" placeholder="XAUUSD / ES / BTC"></div>
<div class="field"><label for="j-pnl">Result (currency)</label><input id="j-pnl" type="number" step="0.01" placeholder="250 or -120"></div>
<div class="field"><label for="j-note">Note</label><input id="j-note" placeholder="Setup / lesson"></div>
<button class="btn btn-gold" type="submit">Add trade</button></div></form><div id="journal-out"></div>''',"Tools","Trading journal")
simple("tools-payout-tracker.html","Payout tracker","Browser-local payout request tracker.",
 '''<h1>Payout tracker</h1><p class="muted">Your own records, in this browser only. This is separate from public payout analytics and from case support.</p>
<form id="payout-form"><div class="filters"><div class="field"><label for="p-date">Requested date</label><input id="p-date" type="date"></div>
<div class="field"><label for="p-firm">Firm (your record)</label><input id="p-firm" required placeholder="Firm name"></div>
<div class="field"><label for="p-amount">Amount</label><input id="p-amount" type="number" min="0" step="0.01"></div>
<div class="field"><label for="p-currency">Currency</label><select id="p-currency"><option>USD</option><option>EUR</option><option>GBP</option><option>AED</option></select></div>
<div class="field"><label for="p-status">Status</label><select id="p-status"><option>Requested</option><option>Under review</option><option>Approved</option><option>Paid</option><option>Denied</option><option>Delayed</option></select></div>
<button class="btn btn-gold" type="submit">Add record</button></div></form><div id="payout-out"></div>
<p class="muted small">If a request stalls beyond the firm's stated window, <a href="cases.html">case support</a> explains how to document it.</p>''',"Tools","Payout tracker")

CATS=[("instant-funding","Instant funding","No evaluation phase; usually higher fees, tighter trailing drawdown and consistency rules. Compare total cost and payout conditions, not just speed to funded."),
("demo-accounts","Demo accounts","A free demo tests platform feel and execution interface. It cannot test payout behaviour, rule enforcement or support quality — the things that decide whether a firm is worth paying."),
("news-trading","News trading allowed","Firms differ on windows around high-impact releases. Verify the exact minutes, instruments and whether evaluation and funded rules differ."),
("ea-trading","EA / automation allowed","Expert advisors, bots and copy trading each need explicit permission. Latency and arbitrage strategies are commonly prohibited even where EAs are allowed."),
("weekend-holding","Weekend holding","Holding over the weekend exposes you to gap risk. Confirm which account types allow it and whether swaps or fees apply."),
("payout-methods","Payout methods","Bank transfer, crypto and payout platforms differ in speed, fees and country coverage. Confirm your country can actually receive the method before buying."),
("payment-methods","Payment methods","How you pay the evaluation fee: card, bank, crypto. Keep invoices — they are the first document in any dispute file."),
("platforms","Trading platforms","MT5, cTrader, DXtrade, Tradovate, NinjaTrader and custom web platforms. Platform choice affects instruments, automation and data fees.")]
simple("categories.html","Firm categories","Browse by need — pages exist only where they can be explained honestly.",
 '<h1>Firm categories</h1><p class="muted">Category membership for real firms publishes only after verification. Each page explains what to check, so it is useful before the data lands.</p><div class="grid g3">'+
 "".join(f'<a class="card" href="{s}.html"><h3>{t}</h3><p class="muted small">{d}</p></a>' for s,t,d in CATS)+
 '<a class="card" href="unlisted-firms.html"><h3>Suggest an unlisted firm</h3><p class="muted small">Tell us who is missing. Suggestions are moderated; listing is never pay-to-play.</p></a></div>',"Firms","Categories")
for slug,title,desc in CATS:
    simple(slug+".html",title,desc,
     f'''<h1>{title}</h1><p class="muted" style="max-width:820px">{desc}</p>
<div class="card empty"><h2>No verified firms in this category yet</h2><p>Membership is assigned only from official terms with a checked date. Until then this page explains the category instead of guessing which firms belong in it.</p>
<p><a class="btn btn-gold" href="firms.html">Browse the directory</a> <a class="btn" href="challenges.html">Test fictional plans</a></p></div>''',"Firms",title)
simple("unlisted-firms.html","Suggest an unlisted firm","Suggest a firm for verification. Demo form.",
 '''<h1>Suggest an unlisted firm</h1><div class="demo-banner">Demo form — nothing is sent. Production suggestions enter a moderation queue; a suggestion never guarantees listing, and firms cannot pay for placement or ratings.</div>
<form data-demo-form="Demo only: suggestion not sent. In production it would enter moderation with source checks before any listing.">
<div class="filters"><div class="field"><label for="u-name">Firm name</label><input id="u-name" required></div>
<div class="field"><label for="u-site">Official website</label><input id="u-site" type="url" placeholder="https://"></div>
<div class="field"><label for="u-market">Market</label><select id="u-market"><option>Forex/CFD</option><option>Futures</option><option>Crypto</option><option>Perpetuals</option></select></div>
<button class="btn btn-gold" type="submit">Suggest (demo)</button></div><div data-form-out></div></form>''',"Firms","Unlisted firms")
ART=[("understand-drawdown","Drawdown, explained without the jargon","Rules","guide-rules"),("payout-process","How prop firm payouts actually work","Payouts","guide-payout"),
("compare-before-you-buy","Compare before you buy: the numbers that matter","Guides","guide-compare"),("challenge-mistakes","Five mistakes that end evaluations early","Education","tools"),
("futures-vs-forex","Futures vs Forex/CFD evaluations","Markets","firms"),("evidence-checklist","The evidence checklist for a payout dispute","Case support","payout")]
simple("insights.html","Insights & education","Original Funded Case articles and guides.",
 '<h1>Insights & education</h1><p class="muted">Original articles written for Funded Case. No scraped competitor content, no invented industry news, no fake view counts. An economic calendar appears only with a licensed feed; until then it is honestly unavailable.</p><div class="grid g3">'+
 "".join(f'<div class="card">{img(i,t)}<span class="badge" style="margin-top:10px">{topic}</span><h3 style="margin-top:8px"><a href="article.html?slug={s}">{t}</a></h3></div>' for s,t,topic,i in ART)+"</div>","Insights")
simple("guides.html","Guides","Funded Case guides for prop traders.",
 '<h1>Guides</h1><div class="grid g3">'+
 "".join(f'<div class="card">{img(i,t)}<h3 style="margin-top:10px"><a href="article.html?slug={s}">{t}</a></h3><p class="muted small">{topic}</p></div>' for s,t,topic,i in ART)+"</div>","Insights","Guides")
simple("article.html","Article","Original Funded Case article.",'<article class="article prose" id="article"></article>',"Insights","Article")
POLICIES=[
("about","About Funded Case","Independent prop firm discovery, comparison, reviews and payout-case support.",
 "<p>Funded Case exists because choosing a prop firm is hard to verify and disputing a payout is hard to document. We build the comparison layer and the case layer in one place, with independence rules that are public: commercial partnerships never buy a better rating, legitimate negative reviews are never removed for payment, and no firm can pay to change a complaint outcome.</p><p>We are not a regulator, court, law firm or payment processor, and we never guarantee funding or payouts.</p>"),
("how-it-works","How Funded Case works","Discover, compare, get supported.",
 "<p><b>Discover:</b> browse the directory with verification status on every profile. <b>Compare:</b> line up firms and plans with unknowns shown as unknowns. <b>Get supported:</b> if a payout stalls, submit a structured case; we screen it, invite the firm to reply by a deadline, facilitate, and record the outcome across 13 visible stages.</p><p>Demo flows in this build use fictional firms and browser-local storage only.</p>"),
("faq","Frequently asked questions","Answers about data, reviews, offers and case support.",None),
("methodology","Methodology","How data, rankings and reviews will be produced.",
 "<p>Every material field carries a source URL, source type, checked date and status: verified, firm claim, unverified, demo or not applicable. Rankings require tracked sales or verified reviews with count thresholds; unknowns sort last. Review averages publish only above a minimum verified count, with distribution shown. Payout analytics require lawful, consented, evidence-based data with coverage stated.</p><p>Until those inputs exist, the honest output is an empty state — which is what V2 shows.</p>"),
("listing-standards","Listing standards","What a firm must provide to be listed with verified data.",
 "<p>A verified listing needs official terms URLs, plan documents, payout policy, country restrictions, company identity and a corrections contact. Fields are checked against those sources and dated. Firms may claim a profile to propose corrections; editors verify before publishing, and changes are logged.</p>"),
("review-standards","Review standards","Verified-experience reviews, dimensions and right of reply.",
 "<p>Reviews require a verified evaluation or funded experience. Dimensions are scored separately. Firms may reply publicly and may flag factual errors for correction; they may not edit scores, remove legitimate reviews or pay for placement. Incentivised reviews, if ever allowed, would be labelled and excluded from averages unless policy says otherwise after legal review.</p>"),
("corrections","Corrections & appeals","How to correct a listing or appeal a case closure.",
 "<p>Anyone can request a correction with a source. Verified corrections update the field, its checked date and the profile correction history. Case closures can be appealed with new evidence or a process error; appeals are reviewed by someone other than the original handler in the production workflow.</p>"),
("cookies","Cookie notice","What this demo build stores.",
 "<p>This static demo sets no advertising or analytics cookies. It uses browser local storage for theme preference, favourites, compare selection, demo journal/payout records, demo cases and simulated portal sessions. Clearing site data removes them. A production cookie banner will cover only cookies actually used.</p><p class='muted'>Draft pending legal approval.</p>"),
("accessibility","Accessibility","Our accessibility commitments and known gaps.",
 "<p>We target keyboard-operable navigation, visible focus, sufficient contrast in both themes, reduced-motion support and labelled tables/cards on mobile. Known gaps in this demo: a full screen-reader and zoom audit is still pending, and some dense tables scroll horizontally on small screens with labelled columns.</p><p class='muted'>Draft pending legal approval.</p>"),
("contact","Contact","Contact Funded Case (demo form).",None)]
for slug,title,desc,body in POLICIES:
    if slug=="faq":
        body=faq([("Is Funded Case a regulator or law firm?","No. We facilitate documented communication. We cannot order a firm to pay."),
        ("Why is firm data marked unverified?","Because it has not yet been checked against official terms. Publishing invented figures would be worse than showing unknowns."),
        ("Does case support cost anything?","Standard complaint intake is planned as free. Any future paid service would be explicit before you commit."),
        ("Can a firm pay for a better rating?","No. Partnerships never buy ratings, review removal or case outcomes."),
        ("Where does my demo data go?","Nowhere. Demo records stay in your browser local storage.")])
    if slug=="contact":
        body='''<div class="demo-banner">Demo form — nothing is sent. Do not include passwords, documents or payment details.</div>
<form data-demo-form="Demo only: message not sent. Production contact routes will publish response-time expectations and a corrections channel.">
<div class="filters"><div class="field"><label for="ct-name">Name</label><input id="ct-name" required></div>
<div class="field"><label for="ct-topic">Topic</label><select id="ct-topic"><option>General</option><option>Data correction</option><option>Case support question</option><option>Business</option><option>Press</option></select></div>
<div class="field"><label for="ct-msg">Message</label><textarea id="ct-msg" rows="4" required></textarea></div>
<button class="btn btn-gold" type="submit">Send (demo)</button></div><div data-form-out></div></form>'''
    simple(slug+".html",title,desc,f'<div class="prose"><h1>{title}</h1>{body}</div>',"Support",title)
LEGAL=[("privacy","Privacy policy","How personal data will be handled. Draft pending legal approval.",
 "<p>Draft pending legal approval. In production, Funded Case will collect only data needed for accounts, reviews and case support; evidence files will be private, access-controlled and retained under a published schedule with export and deletion routes. This static demo collects nothing on a server; demo records stay in your browser.</p>"),
("terms","Terms of use","Terms for using Funded Case. Draft pending legal approval.",
 "<p>Draft pending legal approval. Funded Case provides information and facilitation, not financial advice, legal advice or a guarantee of funding or payout. Firm terms govern your relationship with any firm; always verify current terms on the official site before paying a fee.</p>"),
("affiliate-disclosure","Affiliate disclosure","How affiliate links will be disclosed.",
 "<p>If Funded Case earns commission from an official link, that relationship will be disclosed next to the link. Commission never changes rankings, review scores, listing order presented as independent, or case outcomes. This demo build has no live affiliate tracking.</p>"),
("editorial-policy","Editorial policy","Independence rules for content and ratings.",
 "<p>Commercial partnerships never buy a better rating. No paid removal of legitimate negative reviews. Allegations are never published as established fact without review. Private evidence is never public by default. Corrections are logged with dates.</p>"),
("complaints-policy","Complaints policy","How payout complaints are handled.",
 "<p>Cases move through 13 stages from Submitted to Withdrawn, with a firm reply deadline, clarification and appeal routes. Non-response does not by itself prove wrongdoing. Public summaries require consent and redaction review. Funded Case cannot compel payment.</p>")]
for slug,title,desc,body in LEGAL:
    add(f"legal/{slug}.html",title,desc,f'<section class="section"><div class="wrap prose"><h1>{title}</h1>{body}<p class="muted small">Draft pending legal approval before production launch.</p></div></section>',"Support",title)
simple("for-firms.html","For prop firms","Claim your listing, correct data, respond to reviews and cases.",
 f'''<div class="banner" style="min-height:230px">{img("partner-office","Modern fintech partnership office at dusk",1600,900,lazy=False)}
<div class="banner-in"><h1 style="color:#fff">For prop firms</h1><p style="margin:0">Accurate listings, a free right of reply, and a fair case process — without buying influence.</p></div></div>
<div class="grid g3" style="margin-top:16px">
<div class="card"><h3>Claim your listing</h3><p class="muted small">Propose corrections with sources. Editors verify before publishing; history is logged.</p><a class="btn btn-gold btn-sm" href="claim.html">Claim (demo)</a></div>
<div class="card"><h3>Respond, don't remove</h3><p class="muted small">Reply to reviews and cases publicly. Ratings and outcomes are never for sale.</p><a class="btn btn-sm" href="review-standards.html">Review standards</a></div>
<div class="card"><h3>Partnerships</h3><p class="muted small">Affiliate or data partnerships are disclosed and firewalled from editorial decisions.</p><a class="btn btn-sm" href="partnership.html">Enquire (demo)</a></div></div>
<div class="notice" style="margin-top:16px">Editorial independence: no partnership changes a rating, a review, a ranking presented as independent, or a case outcome. Rewards, referral and affiliate programmes are not offered until an approved business model exists.</div>''',"Business","For firms")
simple("claim.html","Claim your listing (demo)","Demo claim flow for firm representatives.",
 '''<h1>Claim your listing</h1><div class="demo-banner">Demo only. No identity documents, no real credentials, nothing sent. Production claims require verified company contact and editor approval.</div>
<form data-demo-form="Demo only: claim not sent. Production flow verifies company domain/contact before granting representative access.">
<div class="filters"><div class="field"><label for="cl-firm">Firm</label><input id="cl-firm" required></div>
<div class="field"><label for="cl-role">Your role</label><input id="cl-role" required placeholder="Operations lead"></div>
<div class="field"><label for="cl-note">What needs correcting?</label><textarea id="cl-note" rows="3"></textarea></div>
<button class="btn btn-gold" type="submit">Submit claim (demo)</button></div><div data-form-out></div></form>''',"Business","Claim listing")
simple("partnership.html","Partnership enquiry (demo)","Demo partnership enquiry.",
 '''<h1>Partnership enquiry</h1><div class="demo-banner">Demo only — nothing is sent. Any future affiliate arrangement will be disclosed and firewalled from ratings, reviews and case outcomes.</div>
<form data-demo-form="Demo only: enquiry not sent.">
<div class="filters"><div class="field"><label for="pa-company">Company</label><input id="pa-company" required></div>
<div class="field"><label for="pa-type">Type</label><select id="pa-type"><option>Affiliate</option><option>Data</option><option>Content</option><option>Other</option></select></div>
<div class="field"><label for="pa-msg">Message</label><textarea id="pa-msg" rows="3"></textarea></div>
<button class="btn btn-gold" type="submit">Enquire (demo)</button></div><div data-form-out></div></form>''',"Business","Partnership")

# ---------------- demo portals (one-click, simulated) ----------------
PORTALS=[("Trader","dashboard.html","Saved firms, compares, cases, journal, payout tracker, reviews and privacy controls."),
("Partner / Firm","portal-firm.html","Profile edits, plans, review replies, complaint inbox and deadlines."),
("Support / Moderator","portal-support.html","Case queues, evidence checklist, moderation and audit history."),
("Admin","portal-admin.html","Firms, offers, articles, banners, menus and settings."),
("Super Admin","portal-super-admin.html","Roles, permissions, legal content, audit logs and system settings.")]
simple("demo-portals.html","Demo portals — one-click access","Enter any Funded Case portal prototype in one click. Simulated demo, no password.",
 '<h1>Demo portals</h1><div class="demo-banner"><b>One-click demo access.</b> Every portal below is a simulated prototype with synthetic data. No password, no real account, no real credentials — sessions live only in this browser and prove nothing about production access control.</div>'+
 '<p id="portal-session"></p><div class="portal-grid">'+
 "".join(f'<div class="card portal-card"><span class="badge gold">Demo</span><h3 style="margin-top:10px">{name}</h3><p class="muted small">{desc}</p><button class="btn btn-gold btn-block" type="button" data-enter-portal="{name}" data-href="{href}">Enter Demo</button></div>' for name,href,desc in PORTALS)+
 '</div><p class="muted small" style="margin-top:14px">Switch portal or log out from inside any portal. Permissions shown are simulated until the PHP/MySQL backend exists.</p>',
 "Support","Demo portals",noindex=True)
def portal(path,title,role,nav,body):
    side="".join(f'<a href="{h}" class="{"active" if i==0 else ""}">{icon("dot")}<span>{l}</span></a>' for i,(l,h) in enumerate(nav))
    simple(path,title+" (demo)",title+" demo prototype with synthetic data.",
     f'''<div class="demo-banner"><b>{role} demo prototype.</b> Synthetic data only. Permissions are simulated; this is not real authentication and nothing leaves this browser.</div>
<p id="portal-session"></p><h1>{title}</h1>
<div class="side-layout"><nav class="side-nav" aria-label="{role} demo">{side}<a href="demo-portals.html">Switch portal</a></nav>
<div>{body}<div id="portal-enhance" data-portal="{role}"></div></div></div>''',"Support",title,noindex=True)
kpis=lambda items:'<div class="kpis">'+"".join(f'<div class="kpi"><span class="muted small">{l}</span><b>{v}</b><span class="muted small">{s}</span></div>' for l,v,s in items)+"</div>"
portal("dashboard.html","Trader dashboard","Trader",
 [("Overview","dashboard.html"),("Saved firms","favourites.html"),("Compare","compare.html"),("My cases","cases.html"),("Journal","tools-journal.html"),("Payout tracker","tools-payout-tracker.html"),("Reviews","reviews.html"),("Matcher","match.html")],
 kpis([("Saved firms","Local","This browser only"),("Demo cases","3","Fictional summaries"),("Journal","Local","CSV export ready"),("Alerts","Off","Demo setting")])+
 '<div class="card" style="margin-top:14px"><h2>Your workspace</h2><p class="muted">Saved firms, compare selections, journal entries, payout records and demo cases are stored in this browser. Production adds authenticated sync, review verification status, case messages, alerts, profile/privacy export and deletion, and session management.</p><p><a class="btn btn-gold btn-sm" href="favourites.html">Saved firms</a> <a class="btn btn-sm" href="cases.html">My demo cases</a> <a class="btn btn-sm" href="tools-journal.html">Journal</a></p></div>')
portal("portal-firm.html","Partner / firm portal","Firm representative",
 [("Overview","portal-firm.html"),("Claim listing","claim.html"),("Plans","challenges.html"),("Review replies","reviews.html"),("Complaint inbox","cases.html"),("Listing standards","listing-standards.html")],
 kpis([("Claim state","Demo","Not a real claim"),("Open demo cases","2","Fictional firms"),("Reply deadline","Visible","On each case"),("Rating control","None","By design")])+
 '<div class="card" style="margin-top:14px"><h2>Representative workspace</h2><p class="muted">Versioned profile edits, challenge/rule updates, review responses, complaint inbox with deadlines, secure-evidence interface mock, response drafts and team roles. A representative can never change trader ratings or case outcomes. Analytics and affiliate figures are placeholders until real tracking exists.</p></div>')
portal("portal-support.html","Support / moderator portal","Support / moderator",
 [("Queues","portal-support.html"),("Cases","cases.html"),("Reviews","reviews.html"),("Corrections","corrections.html"),("Methodology","methodology.html")],
 kpis([("Demo queue","3","Synthetic cases"),("Awaiting firm","1","Fictional"),("Moderation","Demo","Reasons required"),("Audit","On","Every action logged")])+
 '<div class="card" style="margin-top:14px"><h2>Support workspace</h2><p class="muted">Assignments, evidence checklists, internal notes, trader/firm communication, status transitions across the 13 stages, publication and redaction review, corrections/appeals and a full audit history. Synthetic fixtures only in this prototype.</p><div id="demo-cases" class="grid g3"></div></div>')
portal("portal-admin.html","Admin portal","Admin",
 [("Overview","portal-admin.html"),("Firms","firms.html"),("Offers","offers.html"),("Articles","insights.html"),("Cases","cases.html"),("Reviews","reviews.html")],
 kpis([("Real-brand profiles","8","Pending verification"),("Verified offers","0","Honest empty state"),("Verified reviews","0","Honest empty state"),("Articles","6","Original content")])+
 '<div class="card" style="margin-top:14px"><h2>Admin workspace</h2><p class="muted">Firm and challenge/rule version management, review moderation, case workflow, offer and affiliate-link management, article/media manager, banner/FAQ/menu/footer/branding/theme settings and notifications. Local demo settings do not persist across devices and this is not a production CMS.</p></div>')
portal("portal-super-admin.html","Super Admin portal","Super Admin",
 [("Overview","portal-super-admin.html"),("Admin","portal-admin.html"),("Support","portal-support.html"),("Legal drafts","legal/terms.html"),("Methodology","methodology.html")],
 kpis([("Roles","5","Simulated"),("MFA","Planned","Privileged roles"),("Audit logs","Demo","Append-only in prod"),("Production","Not ready","Backend pending")])+
 '<div class="card" style="margin-top:14px"><h2>Super Admin workspace</h2><p class="muted">Users and role permissions, legal content, system settings and audit logs. In production: MFA for privileged roles, per-record authorization, CSRF protection, rate limits, private evidence storage and backups — specified in docs/production-backend-plan.md, not implemented in this static demo.</p></div>')
# sitemap
all_links=[("Home","index.html"),("Firms","firms.html"),("Challenges","challenges.html"),("Offers","offers.html"),("Rankings","rankings.html"),
("Favourites","favourites.html"),("Reviews","reviews.html"),("Rules","rules.html"),("Spreads","spreads.html"),("Payouts","payouts.html"),
("Cases","cases.html"),("Compare","compare.html"),("Matcher","match.html"),("Tools","tools.html"),("Insights","insights.html"),
("Guides","guides.html"),("Categories","categories.html"),("Forex","forex.html"),("Futures","futures.html"),("Crypto","crypto.html"),
("Perpetuals","perpetuals.html"),("About","about.html"),("How it works","how-it-works.html"),("FAQ","faq.html"),("Methodology","methodology.html"),
("For firms","for-firms.html"),("Demo portals","demo-portals.html"),("Contact","contact.html"),("Privacy","legal/privacy.html"),
("Terms","legal/terms.html"),("Affiliate disclosure","legal/affiliate-disclosure.html"),("Editorial policy","legal/editorial-policy.html"),
("Complaints policy","legal/complaints-policy.html")]
simple("sitemap.html","Sitemap","Every public Funded Case page.",
 '<h1>Sitemap</h1><div class="grid g3">'+"".join(f'<a class="card" href="{h}"><h3>{l}</h3><p class="muted small">{h}</p></a>' for l,h in all_links)+"</div>","Support","Sitemap")

# ---- commercial completion additions ----
EXTRA_TOOLS=[("pip-value","Pip value calculator","Pip value from tick value and ticks per pip.",[("tickValue","Tick value per lot","number","1"),("ticksPerPip","Ticks per pip","number","10")],
 "Pip value per lot = tick value × ticks per pip. Always confirm from your instrument specification; brokers define pips differently for metals, indices and crypto.","Tick value $1, 10 ticks per pip → $10 per pip per lot."),
("lot-size","Lot size calculator","Lots from risk, stop and pip value.",[("riskAmount","Risk amount","number","250"),("stopPips","Stop distance (pips)","number","25"),("pipValue","Pip value per lot","number","10")],
 "Lots = risk ÷ (stop pips × pip value per lot).","Risk $250, 25-pip stop, $10 pip value → 1.0 lot."),
("pnl","P&L calculator","Gross and net profit/loss.",[("lots","Lots","number","1"),("pips","Pips gained (negative for loss)","number","40"),("pipValue","Pip value per lot","number","10"),("costs","Spread/commission/swap costs","number","15")],
 "Gross = lots × pips × pip value. Net = gross − costs you enter.","1 lot × 40 pips × $10 = $400 gross; minus $15 costs = $385 net."),
("growth","Growth calculator","Monthly compounding scenario.",[("start","Starting amount","number","10000"),("monthlyPct","Monthly growth %","number","3"),("months","Months","number","12")],
 "End = start × (1 + monthly%)^months. Scenario arithmetic only, never a forecast.","$10,000 at 3% monthly for 12 months → about $14,257.61 if every month were identical.")]
for slug,name,desc,fields,formula,example in EXTRA_TOOLS:
    inputs="".join(f'<div class="field"><label for="in-{n}">{l}</label><input id="in-{n}" name="{n}" type="{t}" step="any" value="{v}"></div>' for n,l,t,v in fields)
    simple(f"tools-{slug}.html",name,desc,
     f'''<h1>{name}</h1><p class="muted">{desc}</p><div class="grid g2"><div class="card">
<form data-calc="{slug}"><div style="display:grid;gap:12px">{inputs}</div>
<p><button class="btn btn-gold" type="submit">Calculate</button> <button class="btn" type="button" onclick="window.print()">Print</button></p></form><div id="calc-out"></div></div>
<div class="card"><h2>Formula</h2><p class="muted">{formula}</p><h2>Worked example</h2><p class="muted">{example}</p></div></div>
<p style="margin-top:16px"><a href="tools.html">All tools</a></p>''',"Tools",name)
# overwrite tools hub with full list
simple("tools.html","Trader tools","Free calculators and browser-local journal and payout tracker.",
 '<h1>Trader tools</h1><p class="muted">Every calculator shows its formula, a worked example and validation. Nothing you enter leaves this browser.</p><div class="grid g3">'+
 "".join(f'<a class="card" href="tools-{s}.html"><h3>{n}</h3><p class="muted small">{d}</p></a>' for s,n,d,*_ in TOOLS+EXTRA_TOOLS)+
 '<a class="card" href="tools-journal.html"><h3>Trading journal</h3><p class="muted small">Browser-local journal with win rate, profit factor and CSV export.</p></a>'+
 '<a class="card" href="tools-payout-tracker.html"><h3>Payout tracker</h3><p class="muted small">Browser-local record of your own payout requests.</p></a>'+
 '<a class="card" href="match.html"><h3>Matching quiz</h3><p class="muted small">Rule-based guided matcher. Not AI.</p></a></div>',"Tools")
# spreads + payouts with labelled demo datasets and SVG charts
def bars(values,labels):
    mx=max(values);rects=""
    for i,(v,l) in enumerate(zip(values,labels)):
        h=int(v/mx*120);rects+=f'<rect x="{20+i*70}" y="{150-h}" width="44" height="{h}" rx="6" fill="#D4AF37"/><text x="{42+i*70}" y="168" text-anchor="middle" font-size="11" fill="currentColor">{l}</text><text x="{42+i*70}" y="{142-h}" text-anchor="middle" font-size="11" fill="currentColor">{v}</text>'
    return f'<svg viewBox="0 0 {40+len(values)*70} 180" role="img" aria-label="Demo chart" style="width:100%;max-width:640px;color:var(--muted)">{rects}</svg>'
simple("spreads.html","Prop firm spreads","Labelled demo spread dataset until real sampling exists.",
 f'''<h1>Spreads</h1><div class="demo-banner"><b>Demo dataset — not live, not measured.</b> The table and chart below use fictional firms to show the comparison layout. Real spread publication needs a defined sampling method: market, symbol, platform, account, window, timestamp, units and commission treatment.</div>
<div class="filters"><div class="field"><label for="sp-symbol">Instrument (demo)</label><select id="sp-symbol"><option>EURUSD</option><option>XAUUSD</option><option>US30</option><option>BTCUSD</option></select></div>
<span class="muted small">Sample window: fictional · Units: pips · Commission shown separately</span></div>
<div class="table-wrap"><table class="data"><thead><tr><th>Firm (fictional)</th><th>Platform</th><th>Mean spread</th><th>Median spread</th><th>Commission / lot</th><th>Timestamp</th></tr></thead><tbody>
<tr><td>Aurora Capital</td><td>MT5</td><td>0.4</td><td>0.3</td><td>$7</td><td>Demo</td></tr>
<tr><td>Beacon Capital</td><td>cTrader</td><td>0.6</td><td>0.5</td><td>$5</td><td>Demo</td></tr>
<tr><td>Cobalt Capital</td><td>DXtrade</td><td>0.9</td><td>0.8</td><td>$0</td><td>Demo</td></tr>
<tr><td>Delta Capital</td><td>MT5</td><td>1.2</td><td>1.1</td><td>$3</td><td>Demo</td></tr></tbody></table></div>
<div class="card" style="margin-top:14px"><h2>Mean spread by fictional firm (demo)</h2>{bars([4,6,9,12],["Aurora","Beacon","Cobalt","Delta"])}<p class="muted small">Values ×0.1 pips, fictional. Never compare spreads without commission and execution quality.</p></div>''',"Spreads")
simple("payouts.html","Prop firm payouts","Evidence-based payout information, separated from disputes.",
 f'''<h1>Payouts</h1><div class="demo-banner"><b>No verified payout analytics yet.</b> Totals, counts and processing times publish only from lawful, consented, evidence-based data with coverage and methodology. The chart below is a fictional layout demo.</div>
<div class="grid g3">
<div class="card"><h3>Payout analytics</h3><p class="muted small">Verified figures only, with date range, currency, source and coverage. None published yet.</p><span class="badge amber">No verified data yet</span></div>
<div class="card"><h3>Your payout tracker</h3><p class="muted small">Record your own requests in this browser.</p><a class="btn btn-gold btn-sm" href="tools-payout-tracker.html">Open tracker</a></div>
<div class="card"><h3>Payout disputes</h3><p class="muted small">Structured case support with deadlines and a documented outcome.</p><a class="btn btn-gold btn-sm" href="cases.html">Case support</a></div></div>
<div class="card" style="margin-top:14px"><h2>Fictional demo: median processing days by fictional firm</h2>{bars([2,4,6,9],["Aurora","Beacon","Cobalt","Delta"])}
<p class="muted small">Fictional values for layout only. <a href="leaderboard.html">Payout leaderboard (demo)</a> uses privacy-safe fictional identities until real consented records exist.</p></div>''',"Payouts")
simple("leaderboard.html","Payout leaderboard (demo)","Privacy-safe fictional leaderboard until consented records exist.",
 '''<h1>Payout leaderboard</h1><div class="demo-banner"><b>Fictional demo identities.</b> No real trader, firm or payout is represented. A production leaderboard needs lawful consent, evidence and privacy-safe IDs.</div>
<div class="table-wrap"><table class="data"><thead><tr><th>Trader ID</th><th>Firm (fictional)</th><th>Payout (fictional)</th><th>Processing</th></tr></thead><tbody>
<tr><td>TRADER-****01</td><td>Aurora Capital</td><td>$4,200</td><td>2 days</td></tr>
<tr><td>TRADER-****02</td><td>Beacon Capital</td><td>$3,650</td><td>4 days</td></tr>
<tr><td>TRADER-****03</td><td>Cobalt Capital</td><td>$2,980</td><td>6 days</td></tr></tbody></table></div>''',"Payouts","Leaderboard")
simple("calendar.html","Economic calendar","Sample events until a licensed feed is connected.",
 '''<h1>Economic calendar</h1><div class="demo-banner"><b>Sample events, clearly dated.</b> No licensed calendar feed is connected in this build, so these are illustrative rows showing the interface — not real scheduled releases. Production requires a licensed provider; news-trading restrictions must always be checked in firm terms.</div>
<div class="filters"><div class="field"><label for="cal-impact">Impact</label><select id="cal-impact"><option>All</option><option>High</option><option>Medium</option></select></div>
<div class="field"><label for="cal-tz">Timezone</label><select id="cal-tz"><option>Asia/Dubai</option><option>UTC</option><option>Europe/London</option><option>America/New_York</option></select></div></div>
<div class="table-wrap"><table class="data"><thead><tr><th>Date/time (sample)</th><th>Currency</th><th>Event (sample)</th><th>Impact</th><th>Previous</th><th>Forecast</th><th>Actual</th></tr></thead><tbody>
<tr><td>Sample — Mon 13:30</td><td>USD</td><td>Consumer prices (illustrative)</td><td><span class="badge red">High</span></td><td>—</td><td>—</td><td>—</td></tr>
<tr><td>Sample — Wed 15:00</td><td>USD</td><td>Central bank decision (illustrative)</td><td><span class="badge red">High</span></td><td>—</td><td>—</td><td>—</td></tr>
<tr><td>Sample — Fri 11:00</td><td>EUR</td><td>Employment change (illustrative)</td><td><span class="badge amber">Medium</span></td><td>—</td><td>—</td><td>—</td></tr></tbody></table></div>
<p class="muted small">Many firms restrict trading around high-impact releases. The restriction window is a plan rule — see <a href="rules.html">rules matrix</a>.</p>''',"Insights","Economic calendar")
for slug,title,desc,body in [
("rewards","Rewards & programmes (proposed)","Proposed programmes, clearly labelled, no promised rewards.",
 "<p>Loyalty points, review rewards and trader-support programmes are <b>proposed concepts</b> in this build. No points, bonuses or rewards are promised, earned or redeemable. Any launch needs an approved commercial model, terms and legal review.</p><p><a class='btn btn-gold btn-sm' href='loyalty.html'>Loyalty concept</a> <a class='btn btn-sm' href='affiliate-program.html'>Affiliate concept</a> <a class='btn btn-sm' href='referral.html'>Referral concept</a></p>"),
("loyalty","Loyalty programme (proposed)","Proposed loyalty concept, demo only.",
 "<p>Concept only: points for verified reviews and platform activity, redeemable under published terms. Nothing is earned in this demo and no welcome bonus is offered.</p>"),
("affiliate-program","Affiliate programme (proposed)","Proposed affiliate concept with disclosure firewall.",
 "<p>Concept only. Any affiliate arrangement will disclose commission next to links and remain firewalled from ratings, reviews, rankings presented as independent, and case outcomes. No tracking links are live in this build.</p>"),
("referral","Referral programme (proposed)","Proposed referral concept, demo only.",
 "<p>Concept only. No referral rewards are promised or tracked in this demo.</p>"),
("careers","Careers","Working at Funded Case.",
 "<p>No open roles are advertised in this demo build. When hiring opens, roles, location and application routes will be published here — never through unofficial channels asking for payment.</p>"),
("press","Press","Press information and media contact route.",
 "<p>Funded Case is an independent prop firm discovery, comparison and payout-case support platform in demo build. No executive interviews, endorsements or partnership claims are published until they are real and consented. Media enquiries use the <a href='contact.html'>contact route</a>.</p>"),
("report-bug","Report a bug","Report a site bug (demo form).",
 None),
("transparency","Transparency statement","Ownership, independence and data honesty commitments.",
 "<p>Funded Case publishes what it knows and labels what it does not. Real-brand profiles show verification status; fictional demo data is separated and labelled; affiliate relationships, when they exist, are disclosed and firewalled from editorial decisions. Corrections are logged. Sample data from V1 that attached illustrative scores to real firms was removed in V2.</p>"),
("cookie-preferences","Cookie preferences","Manage demo storage preferences.",
 "<p>This demo uses browser local storage for theme, favourites, compare selection and demo records. No advertising or analytics cookies are set. Use the button below to clear demo storage in this browser.</p><p><button class='btn btn-gold' type='button' onclick='Object.keys(localStorage).filter(k=>k.startsWith(\"fc2_\")).forEach(k=>localStorage.removeItem(k));this.textContent=\"Demo storage cleared\"'>Clear demo storage</button></p>")]:
    if slug=="report-bug":
        body='''<div class="demo-banner">Demo form — nothing is sent. No bug bounty is offered in this build.</div>
<form data-demo-form="Demo only: bug report not sent."><div class="filters">
<div class="field"><label for="bug-page">Page</label><input id="bug-page" required placeholder="challenges.html"></div>
<div class="field"><label for="bug-desc">What happened?</label><textarea id="bug-desc" rows="3" required></textarea></div>
<button class="btn btn-gold" type="submit">Report (demo)</button></div><div data-form-out></div></form>'''
    simple(slug+".html",title,desc,f'<div class="prose"><h1>{title}</h1>{body}</div>',"Support",title)
add("legal/marketplace-terms.html","Marketplace terms","Marketplace terms draft pending legal approval.",
 '<section class="section"><div class="wrap prose"><h1>Marketplace terms</h1><p>Draft pending legal approval. Funded Case lists information and facilitates communication; it does not sell evaluations, hold trader funds or guarantee payouts. Purchases happen on firms\' official sites under their terms.</p></div></section>',"Support","Marketplace terms")
simple("challenge.html","Challenge detail","Fictional challenge detail from the demo dataset.",
 '<div id="challenge-detail"></div>',"Challenges","Challenge detail")
# expanded sitemap overwrite
extra_links=all_links+[("Economic calendar","calendar.html"),("Payout leaderboard","leaderboard.html"),("Rewards","rewards.html"),
("Transparency","transparency.html"),("Careers","careers.html"),("Press","press.html"),("Report a bug","report-bug.html"),
("Cookie preferences","cookie-preferences.html"),("Marketplace terms","legal/marketplace-terms.html"),("Fixture sandbox","sandbox.html")]
simple("sitemap.html","Sitemap","Every public Funded Case page.",
 '<h1>Sitemap</h1><div class="grid g3">'+"".join(f'<a class="card" href="{h}"><h3>{l}</h3><p class="muted small">{h}</p></a>' for l,h in extra_links)+"</div>","Support","Sitemap")
if __name__=="__main__":
    print(f"Built {len(PAGES)} pages:")
    for p in PAGES: print(" -",p)
