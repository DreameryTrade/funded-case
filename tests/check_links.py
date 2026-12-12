#!/usr/bin/env python3
"""Link/asset/route checker. Run from repo root: python3 tests/check_links.py
Checks every generated HTML file: internal hrefs/srcs resolve, no absolute
paths, no dead # links, no lorem ipsum, old V1 URLs exist."""
import os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages=[]
for dp,_,fs in os.walk(ROOT):
    if "docs" in dp or "tests" in dp or "screenshots" in dp: continue
    for f in fs:
        if f.endswith(".html"): pages.append(os.path.relpath(os.path.join(dp,f),ROOT))
pages.sort()
errors=[];links=0
for rel in pages:
    text=open(os.path.join(ROOT,rel),encoding="utf-8").read()
    base=os.path.dirname(rel)
    if "lorem ipsum" in text.lower(): errors.append(f"{rel}: lorem ipsum found")
    for m in re.finditer(r'(?:href|src)="([^"]+)"',text):
        url=m.group(1);links+=1
        if url.startswith(("http://","https://","mailto:","tel:","data:")): continue
        if url=="#" or url.startswith("#"): 
            if url=="#": errors.append(f"{rel}: dead # link")
            continue
        if url.startswith("/"): errors.append(f"{rel}: absolute path {url}");continue
        target=url.split("?")[0].split("#")[0]
        if not target: continue
        resolved=os.path.normpath(os.path.join(base,target))
        if not os.path.exists(os.path.join(ROOT,resolved)):
            errors.append(f"{rel}: missing {url} -> {resolved}")
for old in ["firm.html","compare.html","legal/privacy.html","legal/terms.html","legal/affiliate-disclosure.html","legal/editorial-policy.html","legal/complaints-policy.html","index.html","firms.html","cases.html","tools.html","match.html","guides.html","for-firms.html","about.html","dashboard.html","contact.html","reviews.html"]:
    if old not in pages: errors.append(f"old V1 URL missing: {old}")
print(f"Pages: {len(pages)}  Links/assets checked: {links}  Errors: {len(errors)}")
for e in errors: print("ERROR",e)
sys.exit(1 if errors else 0)
