#!/usr/bin/env python3
"""Regenerate public chart data, task guidance and embedded prompts from reviewed sources.
Run after auditing current AA methodology and editing model_data.json, benchmark_catalog.json,
and sweetspots.json. --check is non-mutating and fails on stale generated content.
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import math
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
PLATFORMS={"claude":"Anthropic","codex":"OpenAI","antigravity":"Google","grok":"xAI","local":"Local"}
MD_HEADINGS={"Claude (Anthropic) - for Claude Code and Claude apps":"claude","Codex (OpenAI) - for Codex and ChatGPT":"codex","Gemini (Google)":"antigravity","Grok (xAI)":"grok","Local model (LM Studio)":"local","Team LM Studio server (default loaded model)":"local"}
HTML_HEADINGS={"ChatGPT and Codex":"codex","Claude":"claude","Gemini/Antigravity":"antigravity","Grok":"grok"}

def jread(name): return json.loads((ROOT/name).read_text())
def jsdump(obj): return json.dumps(obj,ensure_ascii=False).replace("</","<\\/")
def dump(obj): return json.dumps(obj,ensure_ascii=False,indent=2)+"\n"
def finite(v): return isinstance(v,(float,int)) and not isinstance(v,bool) and math.isfinite(v)
UNIT_CONTRACT={"index":"index-points","time":"minutes","tb":"percent","ab":"percent","briefcase":"elo","omni":"net-points","hlediamond":"percent","hlediamond_reasoning":"percent","frontiercode":"percent","gdppdf":"percent","frontierphysics":"percent","tb_science":"percent","gdp":"elo","hle":"percent","sci":"percent","osworld":"percent","v_gdpval":"elo","v_hle":"percent","v_terminal":"percent","v_ale":"percent"}
UNIT_SPEC={"index-points":("",[0,100]),"minutes":(" min",[0,None]),"elo":(" Elo",[None,None]),"net-points":("",[-100,100]),"percent":("%",[0,100])}
def validate_units(data,metrics):
    errors=[]
    for key,b in metrics.items():
        kind=UNIT_CONTRACT.get(key)
        if not kind or b.get("unitKind")!=kind or (b.get("unit"),b.get("range"))!=UNIT_SPEC[kind] or not b.get("metricLabel") or not b.get("metricDetail"):
            errors.append(f"{key}: missing or incorrect metric unit contract")
            continue
        lo,hi=b["range"]
        vals=[(row_id(r),r.get(key)) for r in data["aa"]] if b["src"]=="aa" else [(str(r[:3]),r[4]) for r in data["vendor_charts"][b.get("key",key)]["points"]]
        for name,value in vals:
            if value is not None and (not finite(value) or (lo is not None and value<lo) or (hi is not None and value>hi)):
                errors.append(f"{key}: {name} score {value} outside {kind} range")
    for r in data["aa"]:
        if r.get("cost") is not None and (not finite(r["cost"]) or r["cost"]<0):errors.append(f"{row_id(r)}: invalid USD Index cost")
    return errors

def row_id(r): return "|".join(r[x] for x in ("vendor","model","effort"))

def score(row,key,config,suite):
    if not config.get("archive") and row.get("aa_version")!=suite: return None
    value=row.get(key)
    return value if finite(value) else None

def evaluation_cost(row,key,config):
    entry=row.get("evaluation_costs",{}).get(key,{})
    value=entry.get("usd_per_task")
    if entry.get("version")==config["version"] and finite(value) and value>=0 and entry.get("source","").startswith("https://artificialanalysis.ai/") and re.fullmatch(r"\d{4}-\d{2}-\d{2}",entry.get("checked","")):
        return value
    return None

def validate_sources(data,catalog,spots):
    suite=data["aa_index_version"]; rows=data["aa"]; metrics=catalog["benchmarks"]; errors=validate_units(data,metrics)
    if suite!=catalog["suite_version"]: errors.append(f"AA suite mismatch: {suite} / {catalog['suite_version']}")
    if len(set(map(row_id,rows)))!=len(rows): errors.append("duplicate model/effort")
    for k,b in metrics.items():
        if b["src"]!="aa" or b.get("archive"):continue
        n=sum(score(r,k,b,suite) is not None for r in rows)
        if n<b["minimumCoverage"]:errors.append(f"{k}: {n} current results; expected at least {b['minimumCoverage']}; review source/coverage rather than filling missing data")
        if b["costBasis"]=="evaluation-only":
            for r in rows:
                if k in r.get("evaluation_costs",{}) and (score(r,k,b,suite) is None or evaluation_cost(r,k,b) is None):errors.append(f"{k}: invalid cost evidence for {row_id(r)}")
    for k in ["hle","gdp","sci"]:
        if not metrics[k].get("archive"):errors.append(k+" must remain historical")
    for k in ["briefcase","hlediamond","hlediamond_reasoning"]:
        if metrics[k]["costBasis"]!="evaluation-only":errors.append(k+" must never borrow Index cost")
    for k in ["briefcase","gdp"]:
        if metrics[k]["unit"]!=" Elo":errors.append(k+" must be Elo")
    if metrics["hlediamond"]["unit"]!="%" or metrics["hlediamond_reasoning"]["unit"]!="%":errors.append("HLE measures must be percents")
    tasks={t["id"]:t for t in spots["tasks"]}
    if tasks["knowledge"]["bench"]!="briefcase" or tasks["reasoning"]["bench"]!="hlediamond":errors.append("Retired benchmark still driving a current task pick")
    for t in spots["tasks"]:
        b=metrics.get(t["bench"])
        if not b or b.get("archive"):errors.append(f"Invalid active task benchmark: {t['id']}");continue
        if t["id"] in ("knowledge","reasoning"):
            for v,setting in t["vendors"].items():
                for pick in setting.get("chart",{}).values():
                    if not any(r["vendor"]==v and r["model"]+" "+r["effort"]==pick and score(r,t["bench"],b,suite) is not None for r in rows):errors.append(f"Unverified {t['id']} chart pick: {pick}")
    for t in spots["tasks"]:
        for vendor,setting in t["vendors"].items():
            choices=setting.get("chart",{})
            def find(label):
                return next((r for r in rows if r["vendor"]==vendor and r["model"]+" "+r["effort"]==choices.get(label) and r.get("aa_version")==suite),None)
            rec=find("recommended")
            for label in ("budget","mid"):
                alt=find(label)
                if rec and alt and finite(rec.get("cost")) and finite(alt.get("cost")) and alt["cost"]>=rec["cost"]:
                    errors.append(f"{t['id']} {vendor}: {label} costs at least as much as recommendation")
            for field in ("pick","upgrade","budget","mid","exception","callouts"):
                val=setting.get(field,"")
                for value in val if isinstance(val,list) else [val]:
                    if re.search(r"(?<![\w.$])\d+\.\d{5,}(?!\d)",value):
                        errors.append(f"{t['id']} {vendor}: unrounded display number in {field}")
    # Keep component coverage explicit: fail if suite refresh introduces an unclassified score field.
    suite_fields={"index","time","tb","ab","briefcase","omni","hlediamond","frontiercode","gdppdf","frontierphysics","tb_science"}
    if not suite_fields.issubset(metrics):errors.append("Missing current suite chart definitions")
    if errors:raise ValueError("\n".join(errors))

def extract_js(text,name):
    # Each embedded JSON ends at the newline after a semicolon; decode from its start.
    m=re.search(r"const "+name+r"\s*=\s*",text)
    return json.JSONDecoder().raw_decode(text[m.end():])[0]

def replace_js(text,name,obj):
    m=re.search(r"const "+name+r"\s*=\s*",text)
    if not m:raise ValueError("Missing generated "+name)
    _,n=json.JSONDecoder().raw_decode(text[m.end():])
    return text[:m.end()]+jsdump(obj)+text[m.end()+n:]

def btext(b):
    return f"{b['name']}"+(f" {b['version']}" if b.get("version") else "")+(f" · {b['metric']}" if b.get("metric") else "")+f" [{b['basis']}]"

def task_lines(rows,tasks,include_upgrade=True):
    out=[]
    for r,t in zip(rows,tasks):
        text=f"- **{r['task']}** ({t['examples']}): {r['pick'].rstrip('.')}."
        text+=f" Benchmark: {btext(r['benchmark'])}."
        if include_upgrade and r.get("upgrade") not in (None,"n/a",""):
            text+=f" When to switch: {r['upgrade'].rstrip('.')}."
        for key,label in (("mid","Mid-value"),("budget","Budget choice")):
            if r.get(key):text+=f" {label}: {r[key].rstrip(chr(46))}."
        out.append(text)
    return "\n".join(out)

def sections(text,guide,tasks):
    for heading,platform in MD_HEADINGS.items():
        pattern=r"(?ms)^## "+re.escape(heading)+r"\n.*?(?=^## |\Z)"
        if re.search(pattern,text):
            text=re.sub(pattern,lambda _:f"## {heading}\n"+task_lines(guide["platforms"][platform],tasks,include_upgrade=platform!="local" or heading=="Local model (LM Studio)")+"\n\n",text,count=1)
    return text

def revision_text(text,guide,openai=False):
    text=re.sub(r"(?m)^Updated: \d{4}-\d{2}-\d{2}",f"Updated: {guide['updated']}",text,count=1)
    text=re.sub(r"(?m)^Revision: [0-9a-f]{64}",f"Revision: {guide['revision']}",text,count=1)
    text=re.sub(r"(?m)^Start with the lowest-cost available setting[^\n]*",guide["rule"],text,count=1)
    text=re.sub(r"(?m)^Start with the lowest-cost eligible setting[^\n]*",guide["rule"],text,count=1)
    return text

def build():
    data,catalog,spots=jread("model_data.json"),jread("benchmark_catalog.json"),jread("sweetspots.json")
    validate_sources(data,catalog,spots)
    guide=jread("docs/guidance.json");tasks=spots["tasks"]
    guide["updated"]=spots["updated"];guide["rule"]=spots["threshold"]
    guide["benchmark_review"]=data["benchmark_review"];guide["benchmark_catalog"]=catalog
    guide["real_world_tests"]=data["real_world_tests"]
    # Preserve existing platform-specific benchmark semantics for unaffected recommendations.
    for platform,v in PLATFORMS.items():
        prior={r["task"]:r["benchmark"] for r in guide["platforms"][platform]}
        rebuilt=[]
        for t in tasks:
            st=t["vendors"][v]; b=dict(prior[t["task"]])
            if t["id"] in ("knowledge","reasoning"):
                cb=catalog["benchmarks"][t["bench"]]
                b={"name":cb["name"],"version":None,"basis":"unmeasured local configuration" if v=="Local" else "score only; quoted Index cost is composite proxy; evaluation cost unverified"}
            elif t["bench"]=="omni" and v!="Local":
                b={"name":"AA-Omniscience v1.1 Net Score","version":None,"basis":"signed net score, −100 to 100; any AA dollar value is composite Index cost unless explicitly stated otherwise"}
            elif t["bench"] in ("tb","ab","omni") or t["id"]=="computer":
                if v!="Local":b["basis"]+="; any AA dollar value is composite Index cost unless explicitly stated otherwise" if "composite Index cost" not in b["basis"] else ""
            if v!="Local":
                metric=catalog["benchmarks"]["ab" if t["id"]=="computer" and v=="OpenAI" else t["bench"]]
                # Computer-use entries may instead have a workflow proxy, or no verified comparator.
                if t["id"]!="computer" or "OSWorld" in b["name"] or "AutomationBench" in b["name"]:
                    if t["id"]=="computer" and "AutomationBench" in b["name"]:metric=catalog["benchmarks"]["ab"]
                    b["metric"]=metric["metricLabel"]
            entry={"task":t["task"],"pick":st["pick"],"benchmark":b}
            entry.update({k:v for k,v in st.items() if k in ("upgrade","budget","mid","exception","callouts") and v!="n/a"})
            rebuilt.append(entry)
        guide["platforms"][platform]=rebuilt
    guide["best_value"]=[{k:t[k] for k in ("task","best","avoid")} for t in tasks]
    guide.pop("revision",None)
    guide["revision"]=hashlib.sha256(json.dumps(guide,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    out={"docs/guidance.json":dump(guide)}
    for name in ("docs/guidance.md","docs/guidance-openai.md"):
        text=(ROOT/name).read_text();text=revision_text(sections(text,guide,tasks),guide)
        if "## Best value across all vendors" in text:
            best="\n".join(f"- **{t['task']}**: {t['best'].rstrip('.')}. Not worth it: {t['avoid'].rstrip('.')}." for t in tasks)
            text=re.sub(r"(?ms)^## Best value across all vendors\n.*?(?=^## )","## Best value across all vendors\n"+best+"\n\n",text,count=1)
        out[name]=text
    text=(ROOT/"docs/guidance.html").read_text()
    text=re.sub(r"<p>Updated: \d{4}-\d{2}-\d{2}</p>",f"<p>Updated: {guide['updated']}</p>",text,count=1)
    text=re.sub(r"<p>Revision: [0-9a-f]{64}</p>",f"<p>Revision: {guide['revision']}</p>",text,count=1)
    text=re.sub(r"<p>Rule: .*?</p>",f"<p>Rule: {html.escape(guide['rule'])}</p>",text,count=1)
    for title,platform in HTML_HEADINGS.items():
        lines=[]
        for r in guide["platforms"][platform]:
            lines.extend([f"<p>{html.escape(r['task']+' | '+r['pick']+' | '+r.get('upgrade','')+(' | Budget choice: '+r['budget'] if r.get('budget') else '')+(' | Mid-value: '+r['mid'] if r.get('mid') else ''))}</p>",f"<p>Benchmark: {html.escape(btext(r['benchmark']))}.</p>"])
        text=re.sub(r"(?s)(<h2>"+re.escape(title)+r"</h2>\n)(?:<p>.*?</p>\n){20}",lambda m:m[1]+"\n".join(lines)+"\n",text,count=1)
    out["docs/guidance.html"]=text
    text=(ROOT/"docs/index.html").read_text()
    for n,v in (("DATA",data),("SPOTS",spots),("CATALOG",catalog)):text=replace_js(text,n,v)
    share=extract_js(text,"SHARE");share["revision"]=guide["revision"]
    for g in share.get("goals",[]):
        g["text"]=sections(g["text"],guide,tasks)
        if "## Best value across all vendors" in g["text"]:
            best="\n".join(f"- **{t['task']}**: {t['best'].rstrip('.')}. Not worth it: {t['avoid'].rstrip('.')}." for t in tasks)
            g["text"]=re.sub(r"(?ms)^## Best value across all vendors\n.*?(?=^## |\Z)","## Best value across all vendors\n"+best+"\n\n",g["text"],count=1)

        g["text"]=re.sub(r"Updated \d{4}-\d{2}-\d{2}, Revision [0-9a-f]{64}",f"Updated {guide['updated']}, Revision {guide['revision']}",g["text"])
        g["text"]=re.sub(r"(?m)^Start with the lowest-cost (?:available|eligible) setting[^\n]*",guide["rule"],g["text"])
    out["docs/index.html"]=replace_js(text,"SHARE",share)
    edu=(ROOT/"docs/chatgpt-edu/index.html").read_text()
    ed=extract_js(edu,"DATA");ed.update(updated=data["updated"],aa=[r for r in data["aa"] if r["vendor"]=="OpenAI"],aa_index_version=data["aa_index_version"],aa_current_version_withheld=data["aa_current_version_withheld"])
    edu=replace_js(edu,"DATA",ed)
    # The Edu bundle defines SPOTS and EDU in the same declaration.
    m=re.search(r"\bSPOTS\s*=\s*",edu)
    if m:
        _,n=json.JSONDecoder().raw_decode(edu[m.end():]);edu=edu[:m.end()]+jsdump(spots)+edu[m.end()+n:]
    edu=re.sub(r'(?<=REVISION=")[0-9a-f]{64}',guide["revision"],edu)
    edu=replace_js(edu,"METRICS",catalog["benchmarks"])
    out["docs/chatgpt-edu/index.html"]=edu
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--check",action="store_true");ap.add_argument("--freshness",action="store_true")
    a=ap.parse_args()
    out=build(); failures=[]
    for path,text in out.items():
        f=ROOT/path
        if f.read_text()!=text:
            if a.check:failures.append(path)
            else:f.write_text(text)
    if failures:raise SystemExit("Generated files stale: "+", ".join(failures)+"\nRun python3 refresh_public.py, inspect and validate before publishing.")
    c=jread("benchmark_catalog.json")
    if a.freshness and (dt.datetime.now(dt.timezone.utc).date()-dt.date.fromisoformat(c["reviewed"])).days>=c["review_interval_days"]:raise SystemExit("Source/chart review due; verify live AA methodology and coverage before updating reviewed date.")
    print("Benchmark source, coverage and generated guidance checks passed.")

if __name__=="__main__":main()
