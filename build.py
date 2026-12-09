#!/usr/bin/env python3
"""Funded Case — static site generator. All paths relative (GitHub Pages subpath-safe)."""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))

NAV = [("index.html","Home"),("firms.html","Find Prop Firms"),("compare.html","Compare"),("reviews.html","Reviews"),("cases.html","Payout Cases"),("tools.html","Trader Tools"),("guides.html","Guides"),("for-firms.html","For Prop Firms"),("about.html","About")]

def header(active, page=""):
    links = "".join(f'<a href="{h}" class="{"active" if h==active else ""}">{t}</a>' for h,t in NAV)
    return f"""<header class="site"><div class="container header-in">
<a class="logo" href="index.html" aria-label="Funded Case home"><img src="assets/logo.jpg" alt="Funded Case — Prop Firm Reviews | Buy Prop Firm Accounts"></a>
<nav class="main" id="main-nav">{links}</nav>
<div class="header-actions">
<button class="icon-btn" onclick="FC.openSearch()" aria-label="Search">&#8981;</button>
<button class="icon-btn menu-btn" id="menu-btn" aria-label="Menu">&#9776;</button>
<span class="auth-area"></span>
</div></div></header>
<div class="search-overlay" id="search-overlay"><div class="box">
<input id="global-search" type="text" placeholder="Search firms, guides, tools…" oninput="FC.runSearch(this.value)">
<div class="search-results" id="search-results"></div>
<button class="btn btn-ghost" style="margin-top:14px" onclick="FC.closeSearch()">Close</button>
</div></div>"""

FOOTER = """<footer><div class="container"><div class="cols">
<div><a class="logo" href="index.html"><img src="assets/logo.jpg" alt="Funded Case"></a>
<p style="margin-top:14px;font-size:14px">Find. Compare. Trade. Get Supported. The independent transparency and support platform for the prop trading industry.</p>
<p style="margin-top:12px;font-size:13px">Funded Case is an independent information and case-facilitation platform. It is not a regulator, court, payment processor, law firm or guarantor of payouts.</p></div>
<div><h4>Explore</h4><a href="firms.html">All Prop Firms</a><a href="firms.html?sort=score">Top Rated Firms</a><a href="compare.html">Compare Firms</a><a href="reviews.html">Reviews</a><a href="match.html">AI Firm Match</a></div>
<div><h4>Trader Support</h4><a href="cases.html">Submit a Case</a><a href="cases.html#track">Track a Case</a><a href="cases.html">How Case Support Works</a><a href="reviews.html">Review Guidelines</a><a href="about.html">Safety &amp; Verification</a></div>
<div><h4>Tools</h4><a href="tools.html">Drawdown Calculator</a><a href="tools.html">Profit Split Calculator</a><a href="tools.html">Position Size Calculator</a><a href="tools.html#journal">Trading Journal</a><a href="tools.html#payouts">Payout Tracker</a></div>
<div><h4>Company</h4><a href="about.html">About Funded Case</a><a href="contact.html">Contact</a><a href="legal/editorial-policy.html">Editorial Policy</a><a href="legal/affiliate-disclosure.html">Affiliate Disclosure</a><a href="legal/privacy.html">Privacy Policy</a><a href="legal/terms.html">Terms of Use</a><a href="legal/complaints-policy.html">Complaints Policy</a></div>
</div><div class="foot-bottom"><span>© 2026 Funded Case. All rights reserved.</span><span>Sample firm data — verify on official sites. Trading involves risk.</span></div></div></footer>
<div class="modal-back" id="auth-modal"><div class="modal">
<h3 id="auth-title">Welcome back</h3><p style="color:var(--muted);font-size:14px">Demo account — stored only in your browser for this demo build.</p>
<form onsubmit="FC.submitAuth(event)"><label for="auth-name">Your name</label><input id="auth-name" type="text" required placeholder="e.g. Alex Trader">
<label for="auth-email">Email</label><input id="auth-email" type="email" required placeholder="you@example.com">
<label for="auth-pass">Password</label><input id="auth-pass" type="password" required minlength="6" placeholder="At least 6 characters">
<button class="btn btn-gold" id="auth-submit" type="submit" style="width:100%;margin-top:20px">Sign in</button></form>
<button class="btn btn-ghost" style="width:100%;margin-top:10px" onclick="FC.closeAuth()">Cancel</button></div></div>
<div class="tray" id="tray"></div>
<script src="assets/data/firms.js"></script>
<script src="assets/js/app.js"></script>
</body></html>"""

def page(fname, title, desc, active, page_attr, body, head_extra=""):
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Funded Case</title><meta name="description" content="{desc}">
<link rel="icon" href="assets/logo.jpg">
<link rel="stylesheet" href="assets/css/style.css">{head_extra}</head>
<body data-page="{page_attr}">
{header(active, page_attr)}
{body}
{FOOTER}"""
    with open(os.path.join(ROOT, fname), "w") as f:
        f.write(html)

def legal_page(fname, title, body_html):
    # legal pages live in legal/ — use ../ relative paths
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Funded Case</title><meta name="description" content="{title} — Funded Case">
<link rel="icon" href="../assets/logo.jpg">
<link rel="stylesheet" href="../assets/css/style.css"></head>
<body data-page="legal">
<header class="site"><div class="container header-in">
<a class="logo" href="../index.html"><img src="../assets/logo.jpg" alt="Funded Case"></a>
<nav class="main" id="main-nav"><a href="../index.html">Home</a><a href="../firms.html">Find Prop Firms</a><a href="../compare.html">Compare</a><a href="../reviews.html">Reviews</a><a href="../cases.html">Payout Cases</a><a href="../tools.html">Trader Tools</a><a href="../guides.html">Guides</a><a href="../about.html">About</a></nav>
<div class="header-actions"><button class="icon-btn menu-btn" id="menu-btn" aria-label="Menu">&#9776;</button><span class="auth-area"></span></div></div></header>
<main class="section"><div class="container" style="max-width:820px"><h1>{title}</h1><p style="color:var(--muted);margin:8px 0 24px">Last updated: 9 December 2026</p>{body_html}
<p style="margin-top:24px"><a class="btn btn-dark" href="../index.html">← Back to home</a></p></div></main>
<footer><div class="container"><div class="foot-bottom"><span>© 2026 Funded Case. All rights reserved.</span><span><a href="../legal/privacy.html">Privacy</a> · <a href="../legal/terms.html">Terms</a> · <a href="../legal/affiliate-disclosure.html">Affiliate Disclosure</a></span></div></div></footer>
<div class="modal-back" id="auth-modal"><div class="modal"><h3 id="auth-title">Welcome back</h3><form onsubmit="FC.submitAuth(event)"><label>Your name</label><input id="auth-name" type="text" required><label>Email</label><input id="auth-email" type="email" required><label>Password</label><input id="auth-pass" type="password" required minlength="6"><button class="btn btn-gold" id="auth-submit" type="submit" style="width:100%;margin-top:20px">Sign in</button></form><button class="btn btn-ghost" style="width:100%;margin-top:10px" onclick="FC.closeAuth()">Cancel</button></div></div>
<script src="../assets/data/firms.js"></script>
<script src="../assets/js/app.js"></script>
</body></html>"""
    with open(os.path.join(ROOT, "legal", fname), "w") as f:
        f.write(html)

os.makedirs(os.path.join(ROOT, "legal"), exist_ok=True)

# ---------- HOME ----------
page("index.html", "Find the Right Prop Firm", "Compare funding programs, explore trader reviews and access independent support when payout issues arise.", "index.html", "home", """
<section class="hero"><div class="liquid-blob"></div><img class="hero-bg" src="assets/images/hero.jpg" alt="Trader's desk overlooking the Dubai skyline at dusk">
<div class="hero-in">
<p class="eyebrow" style="color:#F2C94C">Prop Firm Reviews &nbsp;|&nbsp; Buy Prop Firm Accounts</p>
<h1>Find the Right <span class="grad-text">Prop Firm.</span><br>Know What You're <span class="grad-text">Signing Up For.</span></h1>
<p class="lead">Compare funding programs, explore trader reviews and access independent support when payout issues arise.</p>
<div class="hero-ctas"><a class="btn btn-gold" href="firms.html">Explore Prop Firms →</a><a class="btn btn-dark" style="border:1px solid rgba(255,255,255,.35)" href="cases.html">Submit a Payout Case</a></div>
<form class="searchbar" action="firms.html" method="get" onsubmit="return true"><input id="hero-search" name="q" type="text" placeholder="Search a prop firm, e.g. FTMO…" aria-label="Search prop firms"><select name="model" aria-label="Challenge type"><option value="">All models</option><option>One-Step</option><option>Two-Step</option><option>Three-Step</option><option>Instant Funding</option></select><button class="btn btn-gold" type="submit">Search</button></form>
<div class="hero-stats"><div><b><span data-count="8">0</span></b><span>firms listed (sample)</span></div><div><b><span data-count="4">0</span></b><span>free trading tools</span></div><div><b><span data-count="13">0</span></b><span>case status stages</span></div><div><b>100%</b><span>independent — no paid ratings</span></div></div>
</div></section>

<section class="section"><div class="container">
<div class="reveal"><p class="eyebrow">The prop firm market, made clear</p><h2 style="font-size:clamp(26px,3.6vw,38px);margin:8px 0 6px">Compare account sizes, fees, drawdown rules<br>and payout conditions — all in one place.</h2>
<p class="lead">Every figure on this site is labelled with its source and last-checked date. Sample data is marked as sample. Nothing here is a paid ranking.</p></div>
<div class="grid g3" style="margin-top:32px">
<div class="card reveal"><h3>1 · Discover</h3><p>Search and filter a structured directory by account size, challenge model, drawdown, profit split and payout frequency.</p><a class="btn btn-ghost btn-sm" style="margin-top:14px" href="firms.html">Browse firms →</a></div>
<div class="card reveal"><h3>2 · Compare</h3><p>Line up to four firms side by side — rules, pricing, sizes, drawdown method and payout terms, with differences highlighted.</p><a class="btn btn-ghost btn-sm" style="margin-top:14px" href="compare.html">Compare firms →</a></div>
<div class="card reveal"><h3>3 · Get supported</h3><p>If a payout stalls, submit a structured case. We review the evidence, contact the firm and keep a documented trail.</p><a class="btn btn-ghost btn-sm" style="margin-top:14px" href="cases.html">Open a case →</a></div>
</div></div></section>

<section class="section off"><div class="container">
<div style="display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap" class="reveal"><div><p class="eyebrow">Featured prop firms</p><h2 style="font-size:clamp(26px,3.6vw,38px);margin-top:8px">Featured firms</h2></div><a class="btn btn-dark" href="firms.html">View all firms →</a></div>
<p style="color:var(--muted);margin-top:8px">Sample data — verify on the official site. Featured placement is illustrative in this demo build and is not a ranking.</p>
<div class="grid g3" id="featured" style="margin-top:24px"></div></div></section>

<section class="section"><div class="container"><div class="banner reveal"><img src="assets/images/payout.jpg" alt="Support advisor helping a trader in a modern office">
<div class="banner-in"><p class="eyebrow" style="color:#F2C94C">Payout support</p><h2>Having trouble with a <span class="grad-text">prop firm payout?</span></h2>
<p>Submit your case securely. Our team reviews the information and may facilitate communication with the prop firm. Facilitation is not a guarantee of payment or legal representation.</p>
<a class="btn btn-gold" href="cases.html">Submit a Case →</a></div></div>
<div class="steps" style="margin-top:20px">
<div class="step reveal"><b>1</b><h4>Submit the issue</h4><p>Tell us what happened, with dates and amounts.</p></div>
<div class="step reveal"><b>2</b><h4>Provide evidence</h4><p>Upload confirmations, screenshots and tickets.</p></div>
<div class="step reveal"><b>3</b><h4>We review it</h4><p>A support agent assesses the evidence fairly.</p></div>
<div class="step reveal"><b>4</b><h4>Firm responds</h4><p>The firm is invited to respond within a deadline.</p></div>
<div class="step reveal"><b>5</b><h4>Outcome shared</h4><p>Status and outcome are communicated to you.</p></div>
</div></div></section>

<section class="section off"><div class="container">
<div class="reveal"><p class="eyebrow">Trader tools</p><h2 style="font-size:clamp(26px,3.6vw,38px);margin:8px 0 6px">Trade with better information.</h2><p class="lead">Free tools that actually calculate — no sign-up required to try them.</p></div>
<div class="grid g4" style="margin-top:28px">
<div class="card reveal"><h3>Drawdown calculator</h3><p>Daily and maximum loss limits for any account size.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="tools.html">Open tool →</a></div>
<div class="card reveal"><h3>Profit split calculator</h3><p>Your share, the firm's share and net payout.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="tools.html">Open tool →</a></div>
<div class="card reveal"><h3>Position size calculator</h3><p>Risk-based position sizing for your stop loss.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="tools.html">Open tool →</a></div>
<div class="card reveal"><h3>AI firm match</h3><p>Answer a few questions, get a shortlist that fits you.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="match.html">Try the matcher →</a></div>
</div>
<div class="banner reveal" style="margin-top:24px;min-height:260px"><img src="assets/images/tools.jpg" alt="Modern trading workstation with charts"><div class="banner-in"><h2>Plus a journal &amp; payout tracker</h2><p>Record trades, track win rate and profit factor, and keep every payout request in one place — private to you.</p><a class="btn btn-gold" href="tools.html">Open all tools →</a></div></div>
</div></section>

<section class="section"><div class="container">
<div class="reveal"><p class="eyebrow">Latest guides</p><h2 style="font-size:clamp(26px,3.6vw,38px);margin:8px 0 24px">Learn the rules before you pay.</h2></div>
<div class="grid g3">
<div class="card guide-card reveal"><img class="guide-img" src="assets/images/guide-rules.jpg" alt="Trader studying printed charts"><div class="pad"><span class="badge">Rule explainer</span><h3 style="margin-top:10px">Drawdown, explained</h3><p>Static vs trailing — and why drawdown breaches more accounts than any other rule.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="guides.html#understand-drawdown">Read guide →</a></div></div>
<div class="card guide-card reveal"><img class="guide-img" src="assets/images/guide-payout.jpg" alt="Phone showing a payment notification beside a laptop"><div class="pad"><span class="badge">Payout guide</span><h3 style="margin-top:10px">How payouts actually work</h3><p>Cycles, minimums, KYC — and what to do when a payout is delayed.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="guides.html#payout-process">Read guide →</a></div></div>
<div class="card guide-card reveal"><img class="guide-img" src="assets/images/guide-compare.jpg" alt="Trader comparing options on a laptop"><div class="pad"><span class="badge">Comparison</span><h3 style="margin-top:10px">Compare before you buy</h3><p>The 10 numbers that matter more than the fee.</p><a class="btn btn-ghost btn-sm" style="margin-top:12px" href="guides.html#compare-before-you-buy">Read guide →</a></div></div>
</div></div></section>

<section class="section off"><div class="container"><div class="grid g2" style="align-items:center">
<div class="reveal"><p class="eyebrow">Trust &amp; transparency</p><h2 style="font-size:clamp(26px,3.6vw,36px);margin:8px 0 12px">A fairer standard for prop firm transparency.</h2>
<p style="color:var(--muted)">Funded Case is built to help traders make informed choices and encourage responsible participation across the prop trading industry. Our rules are simple and public:</p>
<ul style="margin:16px 0 0 20px;color:var(--muted)"><li>Commercial partnerships never buy a better rating.</li><li>No paid removal of a legitimate negative review.</li><li>No firm can pay to change a complaint outcome.</li><li>Allegations are never published as established fact without review.</li><li>Private evidence is never publicly accessible by default.</li></ul>
<a class="btn btn-dark" style="margin-top:20px" href="about.html">How we work →</a></div>
<div class="reveal"><img src="assets/images/about.jpg" alt="Analysts reviewing trading documents together" style="border-radius:18px;box-shadow:var(--shadow-lg)"></div>
</div></div></section>
""")

# ---------- DIRECTORY ----------
page("firms.html", "Find Prop Firms", "Search and filter the prop firm directory by account size, challenge model, drawdown, profit split and payout terms.", "firms.html", "firms", """
<section class="page-head"><div class="container"><h1>Find Prop Firms</h1><p>Search and filter a structured directory. Every firm shows its source and last-checked date — sample data is marked as sample.</p><img src="assets/images/firms.jpg" alt="Glass towers in the Dubai financial district at golden hour"></div></section>
<section class="section"><div class="container">
<div class="filters reveal in">
<div class="filter-row">
<div><label for="dir-q">Search</label><input id="dir-q" type="text" placeholder="Firm name…"></div>
<div><label for="dir-model">Challenge model</label><select id="dir-model"><option value="">All models</option><option>One-Step</option><option>Two-Step</option><option>Three-Step</option><option>Instant Funding</option></select></div>
<div><label for="dir-size">Account size</label><select id="dir-size"><option value="">Any size</option><option value="5000">$5,000</option><option value="10000">$10,000</option><option value="25000">$25,000</option><option value="50000">$50,000</option><option value="100000">$100,000</option><option value="200000">$200,000</option></select></div>
<div><label for="dir-sort">Sort by</label><select id="dir-sort"><option value="score">Review score</option><option value="fee">Lowest fee</option><option value="split">Highest profit split</option><option value="size">Largest account size</option><option value="recent">Most reviews</option></select></div>
</div>
<div style="margin-top:14px"><b style="font-size:14px">Also filter:</b>
<button class="chip" data-dd="news">News trading allowed</button>
<button class="chip" data-dd="ea">EA allowed</button>
<button class="chip" data-dd="weekend">Weekend holding</button></div>
<div style="display:flex;gap:10px;margin-top:16px;flex-wrap:wrap"><button class="btn btn-dark btn-sm" id="dir-reset">Reset filters</button><button class="btn btn-ghost btn-sm" id="dir-share">Share these filters</button><span id="dir-count" style="align-self:center;font-weight:600"></span></div>
</div>
<div class="grid g3" id="dir-results"></div>
<div class="disclosure">Affiliate disclosure: Funded Case may earn a commission when you use certain links on this website. This does not affect our review methodology, complaint handling or editorial assessments. Paid placement is always labelled and is never presented as an independent ranking.</div>
</div></section>
""")

# ---------- FIRM PROFILE ----------
page("firm.html", "Firm Profile", "Full prop firm profile: challenge models, rules, payout policy, reviews, cases and FAQ.", "firms.html", "firm", """
<section class="section"><div class="container"><div id="firm-profile"></div>
<p style="margin-top:24px"><a class="btn btn-ghost" href="firms.html">← Back to all firms</a> <a class="btn btn-dark" href="compare.html">Compare firms →</a></p></div></section>
""")

# ---------- COMPARE ----------
page("compare.html", "Compare Prop Firms", "Compare up to four prop firms side by side — rules, pricing, account sizes, drawdown and payout terms.", "compare.html", "compare", """
<section class="page-head"><div class="container"><h1>Compare Prop Firms</h1><p>Pick up to four firms. Differences are highlighted. Sample data — verify every figure on the official site before you buy.</p></div></section>
<section class="section"><div class="container">
<p><b>Choose firms to compare:</b></p><div class="chips" id="compare-picker" style="margin:12px 0 24px"></div>
<div id="compare-table"></div>
<div style="display:flex;gap:10px;margin-top:20px;flex-wrap:wrap"><button class="btn btn-gold" id="cmp-share">Share comparison</button><button class="btn btn-dark" id="cmp-print">Export / Print (PDF)</button><a class="btn btn-ghost" href="firms.html">Add more firms →</a></div>
</div></section>
""")

# ---------- REVIEWS ----------
page("reviews.html", "Prop Firm Reviews", "Read trader reviews, see how verification works, and submit your own review.", "reviews.html", "reviews", """
<section class="page-head"><div class="container"><h1>Reviews</h1><p>Real experiences matter. Reviews are labelled by verification status, and firms get a right of reply. Negative reviews are never removed just because a firm objects.</p></div></section>
<section class="section"><div class="container"><div class="grid g2" style="align-items:start">
<div class="form reveal in"><h2>Write a review</h2><p style="color:var(--muted);font-size:14px">Never include account passwords, card details or identity documents.</p>
<form onsubmit="FC.submitReview(event)">
<label for="rev-firm">Firm</label><select id="rev-firm" data-firms><option value="">Choose a firm…</option></select>
<label for="rev-rel">Your relationship</label><select id="rev-rel"><option>Challenge purchased</option><option>Funded account</option><option>Evaluation only</option><option>Other</option></select>
<div class="form-row"><div><label for="rev-overall">Overall rating (1–5)</label><select id="rev-overall"><option>5</option><option>4</option><option>3</option><option>2</option><option>1</option></select></div>
<div><label for="rev-clarity">Rule clarity (1–5)</label><select id="rev-clarity"><option>5</option><option>4</option><option>3</option><option>2</option><option>1</option></select></div></div>
<div class="form-row"><div><label for="rev-support">Customer support (1–5)</label><select id="rev-support"><option>5</option><option>4</option><option>3</option><option>2</option><option>1</option></select></div>
<div><label for="rev-payout">Payout experience (1–5)</label><select id="rev-payout"><option>5</option><option>4</option><option>3</option><option>2</option><option>1</option></select></div></div>
<label for="rev-text">Your review</label><textarea id="rev-text" placeholder="What happened? Be specific and factual — dates, amounts and what the firm said help other traders."></textarea>
<label for="rev-name">Display name</label><input id="rev-name" type="text" placeholder="Anonymous trader">
<label class="check"><input id="rev-evidence" type="checkbox"> I can provide evidence (redacted receipt or dashboard screenshot) if asked — verification never requires publishing sensitive account information.</label>
<button class="btn btn-gold" type="submit" style="width:100%;margin-top:20px">Submit review</button></form></div>
<div><div class="filters reveal in" style="margin-bottom:16px"><label for="rev-filter">Show reviews for</label><select id="rev-filter" data-firms onchange="renderReviews()"><option value="all">All firms</option></select></div>
<div id="reviews-list" class="grid" style="grid-template-columns:1fr"></div></div>
</div>
<div class="card" style="margin-top:24px"><h3>How verification works</h3><p><b>Verified Experience</b> — purchase or customer relationship checked with proportionate evidence. <b>Evidence Submitted — Review Pending</b> — evidence received, check in progress. <b>Unverified Review</b> — no evidence checked yet. Verification is risk-based; we store only what is needed, restrict access and never publish your documents.</p></div>
</div></section>
""")

# ---------- CASES ----------
page("cases.html", "Payout Cases", "Submit a payout or account complaint, track its progress, and read public redacted case summaries.", "cases.html", "cases", """
<section class="page-head"><div class="container"><h1>Payout Cases</h1><p>Structured, impartial support when a payout or account dispute arises. Facilitation only — we are not a regulator, court, payment processor or law firm, and we cannot guarantee a payout.</p></div></section>
<section class="section"><div class="container"><div class="grid g2" style="align-items:start">
<div class="form reveal in"><h2>Submit a case</h2><p style="color:var(--muted);font-size:14px">Fill in what you can. Optional fields are marked optional. Only information you authorise is shared with the firm.</p>
<form id="case-form">
<div class="form-row"><div><label for="case-name">Your name / display name</label><input id="case-name" type="text" required placeholder="e.g. Alex T."></div>
<div><label for="case-email">Email</label><input id="case-email" type="email" required placeholder="you@example.com"></div></div>
<div class="form-row"><div><label for="case-firm">Prop firm</label><select id="case-firm" data-firms><option value="">Choose a firm…</option></select></div>
<div><label for="case-cat">Issue category</label><select id="case-cat"><option>Payout delayed</option><option>Payout rejected</option><option>Account breached / terminated</option><option>Rule interpretation dispute</option><option>KYC / identity issue</option><option>Challenge purchase issue</option><option>Platform or execution issue</option><option>Refund issue</option><option>Communication / support issue</option><option>Other</option></select></div></div>
<div class="form-row"><div><label for="case-amount">Amount &amp; currency (optional)</label><input id="case-amount" type="text" placeholder="e.g. $1,250 USD"></div>
<div><label for="case-date">Date of incident</label><input id="case-date" type="date" required></div></div>
<label for="case-incident">What happened? Timeline of events</label><textarea id="case-incident" required placeholder="What the firm said, what you did, and when — in order. Be factual and specific."></textarea>
<label class="check"><input type="checkbox" required> I declare that the information I submit is accurate to the best of my knowledge.</label>
<label class="check"><input type="checkbox" id="case-consent-firm" checked> I give permission for Funded Case to contact the firm about this case.</label>
<label class="check"><input type="checkbox" id="case-consent-publish"> I also consent to a redacted public summary being published (optional, separate — you can change this later).</label>
<button class="btn btn-gold" type="submit" style="width:100%;margin-top:20px">Submit my case</button></form>
<div id="case-result"></div></div>
<div><div class="form reveal in" id="track"><h2>Track a case</h2><p style="color:var(--muted);font-size:14px">Enter the case ID you received when you submitted, e.g. FC-2026-1234.</p>
<label for="track-id">Case ID</label><input id="track-id" type="text" placeholder="FC-2026-…">
<button class="btn btn-dark" style="margin-top:14px" onclick="FC.trackCase()">Track case →</button>
<div id="track-result" style="margin-top:18px"></div></div>
<div class="card" style="margin-top:20px"><h3>How a case works</h3><ol style="margin-left:20px;color:var(--muted)"><li>Submitted — we receive your case.</li><li>Screening — completeness, scope and eligibility.</li><li>Under review — evidence assessment.</li><li>Firm contacted — the firm gets a response deadline.</li><li>Facilitation — follow-up communication.</li><li>Outcome — resolved, partially resolved or unresolved, with the basis recorded.</li></ol><p style="margin-top:12px;font-size:14px;color:var(--muted)">If a firm does not respond, we record the attempts and mark the case “No firm response received”. Non-response is not proof the allegation is true.</p></div></div>
</div>
<h2 style="margin:44px 0 18px">Public case summaries</h2><p style="color:var(--muted);margin-bottom:18px">Redacted summaries, published only with trader consent and after privacy review. No personal data, account credentials or private correspondence is ever published.</p>
<div class="grid g3" id="public-cases"></div>
</div></section>
""")

# ---------- TOOLS ----------
page("tools.html", "Trader Tools", "Free trading calculators, a trading journal and a payout tracker — all working, no sign-up needed to try.", "tools.html", "tools", """
<section class="page-head"><div class="container"><h1>Trader Tools</h1><p>Free, working tools. Results are estimates — firms calculate drawdown and contract sizes differently, so always confirm the exact rules.</p><img src="assets/images/tools.jpg" alt="Trading workstation with charts and calculators"></div></section>
<section class="section"><div class="container"><div class="tool-grid">
<div class="form reveal in"><h3>Drawdown calculator</h3>
<label for="dd-balance">Account balance ($)</label><input id="dd-balance" type="number" value="100000">
<div class="form-row"><div><label for="dd-daily">Daily drawdown (%)</label><input id="dd-daily" type="number" value="5" step="0.1"></div><div><label for="dd-max">Maximum drawdown (%)</label><input id="dd-max" type="number" value="10" step="0.1"></div></div>
<label for="dd-equity">Current equity ($) — optional</label><input id="dd-equity" type="number" value="100000">
<div class="result" id="dd-out"></div></div>
<div class="form reveal in"><h3>Profit split calculator</h3>
<label for="ps-gross">Gross profit ($)</label><input id="ps-gross" type="number" value="5000">
<div class="form-row"><div><label for="ps-split">Your profit split (%)</label><input id="ps-split" type="number" value="80"></div><div><label for="ps-fees">Fees / deductions ($)</label><input id="ps-fees" type="number" value="0"></div></div>
<div class="result" id="ps-out"></div></div>
<div class="form reveal in"><h3>Challenge fee calculator</h3>
<label for="cf-fee">Challenge price ($)</label><input id="cf-fee" type="number" value="155">
<div class="form-row"><div><label for="cf-addons">Add-ons ($)</label><input id="cf-addons" type="number" value="0"></div><div><label for="cf-tax">Taxes / payment fees ($)</label><input id="cf-tax" type="number" value="0"></div></div>
<div class="result" id="cf-out"></div></div>
<div class="form reveal in"><h3>Position size calculator</h3>
<label for="pz-balance">Account balance ($)</label><input id="pz-balance" type="number" value="100000">
<div class="form-row"><div><label for="pz-risk">Risk per trade (%)</label><input id="pz-risk" type="number" value="1" step="0.1"></div><div><label for="pz-entry">Entry price</label><input id="pz-entry" type="number" value="1.0850" step="0.0001"></div></div>
<label for="pz-sl">Stop loss price</label><input id="pz-sl" type="number" value="1.0800" step="0.0001">
<div class="result" id="pz-out"></div></div>
</div>
<div class="grid g2" style="margin-top:20px;align-items:start">
<div class="form reveal in"><h3>Prop firm rule checker</h3><p style="color:var(--muted);font-size:14px">Ask about a firm's rules. Answers come from the firm's data on this site, with source and last-checked date. If it is not verified, we say so.</p>
<label for="rc-firm">Firm</label><select id="rc-firm" data-firms><option value="">Choose a firm…</option></select>
<label for="rc-q">Your question</label><input id="rc-q" type="text" placeholder="e.g. Can I trade news? How is drawdown calculated?">
<button class="btn btn-dark" id="rule-check" style="margin-top:14px">Check the rule →</button>
<div id="rc-out" style="margin-top:14px"></div></div>
<div class="form reveal in" id="payouts"><h3>Payout tracker</h3><p style="color:var(--muted);font-size:14px">Privately record your payout requests. This is your own tracker, not a live confirmation of a firm's payment system.</p>
<form id="payout-form"><div class="form-row"><div><label for="po-firm">Firm</label><select id="po-firm" data-firms><option value="">Choose…</option></select></div><div><label for="po-amount">Amount ($)</label><input id="po-amount" type="number" required></div></div>
<div class="form-row"><div><label for="po-date">Request date</label><input id="po-date" type="date" required></div><div><label for="po-status">Status</label><select id="po-status"><option>Requested</option><option>Processing</option><option>Paid</option><option>Rejected</option><option>Delayed</option></select></div></div>
<button class="btn btn-gold" type="submit" style="width:100%;margin-top:16px">Add payout record</button></form>
<div class="result" id="payout-list" style="margin-top:16px"></div></div>
</div>
<div class="form reveal in" id="journal" style="margin-top:20px"><h3>Trading journal</h3><p style="color:var(--muted);font-size:14px">Log trades, see win rate and profit factor. Stored only in your browser for this demo build.</p>
<form id="journal-form"><div class="form-row"><div><label for="j-pair">Instrument</label><input id="j-pair" type="text" placeholder="e.g. EUR/USD"></div><div><label for="j-side">Side</label><select id="j-side"><option>Long</option><option>Short</option></select></div></div>
<div class="form-row"><div><label for="j-risk">Risk ($)</label><input id="j-risk" type="number" placeholder="100"></div><div><label for="j-result">Result ($)</label><input id="j-result" type="number" placeholder="e.g. 250 or -120"></div></div>
<button class="btn btn-gold" type="submit" style="margin-top:14px">Add trade</button> <button class="btn btn-ghost" type="button" id="journal-export">Export CSV</button></form>
<div class="result" id="journal-stats" style="margin-top:16px"></div>
<div class="result" id="journal-list" style="margin-top:12px"></div></div>
</div></section>
""")

# ---------- GUIDES / MATCH / FOR-FIRMS / ABOUT / DASHBOARD / CONTACT ----------
page("guides.html", "Guides", "Prop firm reviews, challenge rule explainers, payout guides and trader education.", "guides.html", "guides", """
<section class="page-head"><div class="container"><h1>Guides</h1><p>Challenge rule explainers, payout guides and trader education — written to help you read the fine print before you pay.</p></div></section>
<section class="section"><div class="container"><div class="grid g2" id="guides-list"></div></div></section>
""")

page("match.html", "AI Firm Match", "Answer a few questions and get a shortlist of firms that match how you trade. Rule-based matcher — commission never affects the order.", "tools.html", "match", """
<section class="page-head"><div class="container"><h1>AI Firm Match</h1><p>A guided matcher, not a recommendation. It ranks firms only by how many of your stated preferences they match — never by commission.</p></div></section>
<section class="section"><div class="container" style="max-width:760px"><div class="form reveal in">
<form id="match-form">
<div class="form-row"><div><label for="m-size">Preferred account size ($)</label><select id="m-size"><option value="10000">$10,000</option><option value="25000">$25,000</option><option value="50000" selected>$50,000</option><option value="100000">$100,000</option><option value="200000">$200,000</option></select></div>
<div><label for="m-budget">Max challenge budget ($)</label><input id="m-budget" type="number" value="200"></div></div>
<div class="form-row"><div><label for="m-model">Challenge model</label><select id="m-model"><option value="">Any</option><option>One-Step</option><option>Two-Step</option><option>Instant Funding</option></select></div>
<div><label for="m-news">Need news trading?</label><select id="m-news"><option value="no">Not important</option><option value="yes">Yes, important</option></select></div></div>
<div class="form-row"><div><label for="m-ea">Need EA / automated trading?</label><select id="m-ea"><option value="no">Not important</option><option value="yes">Yes, important</option></select></div>
<div><label for="m-payout">Payout preference</label><select id="m-payout"><option value="any">Any</option><option value="fast">As fast as possible</option></select></div></div>
<button class="btn btn-gold" type="submit" style="width:100%;margin-top:20px">Find my shortlist →</button></form></div>
<div id="match-out" style="margin-top:20px"></div></div></section>
""")

page("for-firms.html", "For Prop Firms", "Claim your profile, respond to cases and manage your public listing — partnership never buys a rating or a complaint outcome.", "for-firms.html", "firms", """
<section class="page-head"><div class="container"><h1>For Prop Firms</h1><p>Claim your profile, keep your rules accurate, respond to cases and reach traders who are comparing firms right now.</p><img src="assets/images/firms.jpg" alt="Modern glass towers in the Dubai financial district"></div></section>
<section class="section"><div class="container"><div class="grid g3">
<div class="card reveal"><h3>Free claimed profile</h3><p>Verify control of your official domain or company email, then keep your company details, challenge models and payout policy up to date.</p></div>
<div class="card reveal"><h3>Respond to cases</h3><p>Get a secure response centre for every case: deadlines, evidence requests and a public response composer. Responding is free — a firm never has to pay to answer a complaint.</p></div>
<div class="card reveal"><h3>Optional sponsored placement</h3><p>Clearly labelled sponsored placements and analytics packages are available. We never sell higher review scores, removal of legitimate reviews, or preferential complaint outcomes.</p></div>
</div>
<div class="grid g2" style="margin-top:24px;align-items:start">
<div class="form reveal in"><h2>Claim your profile</h2><p style="color:var(--muted);font-size:14px">Demo form — submissions are confirmed on screen in this build; a real verification workflow follows in the next phase.</p>
<form onsubmit="event.preventDefault();this.innerHTML='<h3>Request received</h3><p>Thank you. Our team will contact you at the company email you provided to verify control of the domain. Partnership status and profile verification are separate — claiming a profile does not buy a rating.</p>';toast('Claim request received.')">
<label>Company / brand name</label><input type="text" required placeholder="e.g. Example Capital">
<label>Official website</label><input type="text" required placeholder="https://example.com">
<label>Company email</label><input type="email" required placeholder="team@example.com">
<label>Your role</label><input type="text" required placeholder="e.g. Head of Operations">
<button class="btn btn-gold" type="submit" style="width:100%;margin-top:20px">Request profile claim →</button></form></div>
<div><div class="card reveal"><h3>Listing standards</h3><ul style="margin-left:20px;color:var(--muted)"><li>Rules must be sourced from official documents, with a last-checked date.</li><li>Material rule changes keep historical versions.</li><li>Firms get a fair opportunity to respond to every case.</li><li>Paid features are always labelled.</li></ul></div>
<div class="card reveal" style="margin-top:16px"><h3>Partner portal — coming with Phase 3</h3><p>Company dashboard, challenge management, complaint inbox, team roles and listing analytics. The portal is planned, not live yet — this page is the honest starting point.</p><a class="btn btn-dark btn-sm" style="margin-top:12px" href="contact.html">Talk to us →</a></div></div>
</div></div></section>
""")

page("about.html", "About Funded Case", "Funded Case is the independent transparency and support platform for the prop trading industry.", "about.html", "about", """
<section class="page-head"><div class="container"><h1>About Funded Case</h1><p>Find. Compare. Trade. Get Supported.</p><img src="assets/images/about.jpg" alt="Analysts reviewing trading documents together"></div></section>
<section class="section"><div class="container" style="max-width:820px">
<div class="reveal"><h2 style="font-size:28px">What we do</h2><p style="margin-top:12px;color:var(--muted)">Funded Case helps traders discover prop firms, compare challenge rules, fees, account sizes and payout terms, read reviews and understand a firm's reputation — and seek structured support when a payout or account dispute arises.</p>
<p style="margin-top:12px;color:var(--muted)">We also give prop firms a dedicated place to maintain company information, respond to complaints, provide evidence and manage their public profile.</p></div>
<div class="reveal" style="margin-top:32px"><h2 style="font-size:28px">What we are not</h2><p style="margin-top:12px;color:var(--muted)">We are an independent information and case-facilitation platform. We are not a regulator, court, payment processor, law firm or guarantor of payouts. We cannot compel a prop firm to pay a trader — and we will never claim otherwise.</p></div>
<div class="reveal" style="margin-top:32px"><h2 style="font-size:28px">Our principles</h2><ul style="margin:12px 0 0 20px;color:var(--muted)"><li>Trader-first, evidence-led and commercially transparent.</li><li>Verified facts, company claims and user opinions are kept clearly distinct.</li><li>No paid manipulation of reviews, ratings or complaint outcomes.</li><li>Every complaint gets a consistent process and an audit trail.</li><li>Companies receive a fair opportunity to respond.</li><li>No public accusation based solely on an unverified allegation.</li></ul></div>
<div class="reveal" style="margin-top:32px"><h2 style="font-size:28px">Safety &amp; verification</h2><p style="margin-top:12px;color:var(--muted)">Review verification is risk-based and proportionate. We never ask you to publish account passwords, full card details, identity documents or private credentials. Evidence is stored access-controlled, and public case summaries are redacted and published only with your separate consent.</p></div>
<div style="margin-top:32px"><a class="btn btn-gold" href="firms.html">Explore prop firms →</a> <a class="btn btn-dark" href="contact.html">Contact us</a></div>
</div></section>
""")

page("dashboard.html", "My Dashboard", "Your saved firms, comparisons, reviews, cases and payout tracker.", "index.html", "dashboard", """
<section class="page-head"><div class="container"><h1>My Dashboard</h1><p>Your saved firms, comparisons, reviews, cases and payout tracker — all in one place.</p></div></section>
<section class="section"><div class="container"><div id="dash-body"></div></div></section>
""")

page("contact.html", "Contact", "Contact Funded Case — corrections, firm claims, press and general enquiries.", "about.html", "contact", """
<section class="section"><div class="container" style="max-width:760px"><div class="form reveal in"><h1 style="font-size:32px">Contact us</h1>
<p style="color:var(--muted)">Corrections, firm claims, press and general enquiries. For a payout problem, please use <a href="cases.html" style="text-decoration:underline">Submit a Case</a> instead — it gives us everything we need to help.</p>
<form onsubmit="event.preventDefault();this.innerHTML='<h3>Message sent</h3><p>Thank you — we will reply to the email you provided. (Demo build: your message was confirmed on screen and not emailed anywhere.)</p>';toast('Message sent.')">
<label>Your name</label><input type="text" required>
<label>Email</label><input type="email" required>
<label>Topic</label><select><option>General enquiry</option><option>Correction to a listing</option><option>Firm profile claim</option><option>Press</option><option>Review appeal</option></select>
<label>Message</label><textarea required placeholder="How can we help?"></textarea>
<button class="btn btn-gold" type="submit" style="width:100%;margin-top:20px">Send message →</button></form></div></div></section>
""")

# ---------- LEGAL ----------
legal_page("privacy.html", "Privacy Policy", """<p>Funded Case collects only what it needs: account details you provide, reviews and cases you submit, and evidence you choose to upload. Evidence is stored access-controlled and is never published by default. You can request an export or deletion of your data, subject to legal retention obligations for case records.</p><p>We do not sell personal data. Analytics, if enabled, are aggregated. Cookies are used for sign-in and preferences only in this demo build.</p><p>Contact us about privacy via the <a href="../contact.html">contact page</a>.</p>""")
legal_page("terms.html", "Terms of Use", """<p>Funded Case provides information and case facilitation. Information on this site is for general guidance only and is not financial advice. Firm data is labelled with its source and last-checked date; sample data is marked as sample. Always verify rules, fees and payout terms on a firm's official website before you buy.</p><p>Trading involves substantial risk of loss. Funded Case does not guarantee funding, withdrawals or dispute outcomes, and is not a regulator, court or law firm. Reviews are user opinions; we moderate for abuse and fraud but do not verify every statement as fact.</p><p>By using this site you agree not to submit false information, impersonate others, or upload unlawful or malicious content.</p>""")
legal_page("affiliate-disclosure.html", "Affiliate Disclosure", """<p>Funded Case may earn a commission when you use certain links on this website. This does not affect our review methodology, complaint handling or editorial assessments.</p><p>Paid placements are clearly labelled and are never presented as an independent ranking. A company cannot pay for a better rating, removal of a legitimate negative review, or a preferential complaint outcome.</p><p>Outbound links use a first-party redirect to the firm's official destination. We do not hide destinations or mislead users about tracking.</p>""")
legal_page("editorial-policy.html", "Editorial Policy", """<p>Our methodology: firm data is gathered from official company sources and verified company submissions, with source and last-checked dates shown. Sample data is clearly labelled. Ratings are calculated from eligible reviews using a published formula; small samples are not presented as statistically reliable.</p><p>Corrections: material factual errors are corrected transparently, with a correction note. Firms and traders can appeal moderation and case decisions with new evidence. Review moderation is separate from affiliate sales.</p>""")
legal_page("complaints-policy.html", "Complaints Policy", """<p>Funded Case accepts payout and account-related complaints through a structured process: submission, screening, evidence review, firm contact with a response deadline, facilitation, and a recorded outcome — resolved, partially resolved or unresolved.</p><p>We are not an ombudsman, regulator or arbitrator. We cannot compel payment. Public summaries are published only with the trader's separate consent, after redaction and privacy review, and firms always get a fair right of reply. Non-response by a firm is recorded, but is not described as proof of wrongdoing.</p><p>Appeals and corrections: traders and firms can submit new evidence or request a correction at any time via the contact page.</p>""")

print("Built pages OK")
