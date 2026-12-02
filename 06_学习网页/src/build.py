# -*- coding: utf-8 -*-
import json, re, subprocess, sys, os, datetime
sys.path.insert(0, os.path.dirname(__file__))
from c_points import COURSE, MODULES, SOURCES, POINTS, STORYLINE, GLOSSARY, ROUTE, CATS, CLUSTERS
from c_lessons1 import L0, L1, L2, L3
from c_lessons2 import L4, L5, LR2
from c_lessons3 import L6, L7
from c_lessons4 import L8, L9, L10
from c_questions2 import Q2
from c_questions import Q
from c_papers import PAPERS, FIGS
from c_evidence import E as EVID
from c_supplement import FIXES, SUP
Q = Q + Q2
from c_points import ABBR
import html as _html

LESSONS = [L0, L1, L2, L3, L4, L5, LR2, L6, L7, L8, L9, L10]
LESSON_LABEL = {"L0": "第 0 课", "L1": "第 1 课", "L2": "第 2 课", "L3": "第 3 课", "L4": "第 4 课", "L5": "第 5 课", "LR2": "方向 2 专题", "L6": "第 6 课", "L7": "第 7 课", "L8": "第 8 课", "L9": "第 9 课", "L10": "第 10 课"}
UNITS = [
 {"name": "定向", "cat": "base", "lessons": ["L0"]},
 {"name": "化学基础速补", "cat": "base", "lessons": ["L1", "L2", "L3"]},
 {"name": "有机氟化学", "cat": "base", "lessons": ["L4"]},
 {"name": "降解化学原理", "cat": "base", "lessons": ["L5", "L7"]},
 {"name": "TFA 环境科学", "cat": "base", "lessons": ["L6"]},
 {"name": "研究方向 2", "cat": "spec", "lessons": ["LR2"]},
 {"name": "方法精读", "cat": "spec", "lessons": ["L8"]},
 {"name": "分析与实验", "cat": "method", "lessons": ["L9"]},
 {"name": "读文献与研究设计", "cat": "lit", "lessons": ["L10"]},
]

pid = {p["id"]: p for p in POINTS}
# --- 校验：前置存在、顺序、无环
errs = []
seen = set()
for p in POINTS:
    for e in p["pre"]:
        if e["id"] not in pid: errs.append(f"{p['id']} 前置不存在 {e['id']}")
        elif e["id"] not in seen and e["kind"] == "hard": errs.append(f"{p['id']} 早于 hard 前置 {e['id']}")
    seen.add(p["id"])
for i, p in enumerate(POINTS): p["no"] = i + 1
qids = set()
for q in Q:
    assert q["id"] not in qids, q["id"]; qids.add(q["id"])
    for x in q["points"]:
        if x not in pid: errs.append(f"{q['id']} 知识点不存在 {x}")
for L in LESSONS:
    for s in L["steps"]:
        for x in s["points"]:
            if x not in pid: errs.append(f"{L['id']} 步骤知识点不存在 {x}")
# 每个已生成知识点至少一道题
gen_pts = {x for L in LESSONS for x in L["points"]}
for x in gen_pts:
    if not any(x in q["points"] for q in Q): errs.append(f"知识点无题 {x}")

# --- 证据与文献：追加到步骤正文，并展开论文卡片和原文图
def paper_html(pid_):
    p = PAPERS[pid_]
    warn = '' if p['depth'].startswith('全文') else '<p class="small warn">只读到摘要或部分内容：下面的条件和数字引用前请核对原文。</p>'
    return (f'<details class="pcard"><summary><span class="chip">论文</span> <b>{p["cite"]}</b> · <i>{p["journal"]}</i> <span class="chip">读取深度：{p["depth"]}</span></summary>'
            f'<div class="pcb"><p class="ptitle">{p["title"]}</p>{warn}<p><b>研究了什么：</b>{p["studied"]}</p><p><b>怎么做的：</b>{p["method"]}</p><p><b>发现：</b>{p["finding"]}</p>'
            f'<p class="small"><a href="https://doi.org/{p["doi"]}" target="_blank" rel="noopener">doi:{p["doi"]}</a> · 许可：{p["license"]}</p></div></details>')
def fig_html(fid):
    f = FIGS[fid]; p = PAPERS[f['paper']]
    return (f'<figure class="pfig" id="fig-{fid}"><img src="{f["file"]}" alt="{_html.escape(f["title"])}" loading="lazy" data-zoom="{f["file"]}">'
            f'<figcaption><div class="flab">{f["label"]}　{f["title"]}</div><dl><dt>这张图是什么</dt><dd>{f["what"]}</dd><dt>怎么看</dt><dd>{f["how"]}</dd><dt>能看出什么</dt><dd>{f["key"]}</dd>'
            f'<dt>出处</dt><dd>{p["cite"]}，<i>{p["journal"]}</i>，<a href="https://doi.org/{p["doi"]}" target="_blank" rel="noopener">doi:{p["doi"]}</a>。原图未经修改，按 {p["license"]} 许可转载；点击图片可放大。</dd></dl></figcaption></figure>')
def expand(s):
    s = re.sub(r'\[\[paper:([\w-]+)\]\]', lambda m: paper_html(m.group(1)), s)
    return re.sub(r'\[\[fig:([\w-]+)\]\]', lambda m: fig_html(m.group(1)), s)
for k in EVID:
    for x in re.findall(r'\[\[(paper|fig):([\w-]+)\]\]', EVID[k]):
        if (x[0]=='paper' and x[1] not in PAPERS) or (x[0]=='fig' and x[1] not in FIGS): errs.append(f"{k} 引用不存在 {x}")
for L in LESSONS:
    for i, s in enumerate(L["steps"]):
        for (fl, fi, fo, fn) in FIXES:
            if fl == L["id"] and fi == i:
                if fo not in s["body"]: errs.append(f"{fl} 步{fi} 更正未命中：{fo[:30]}")
                s["body"] = s["body"].replace(fo, fn)
        if (L["id"], i) in SUP: s["body"] = s["body"] + SUP[(L["id"], i)]; s["updated"] = True
        for x in re.findall(r'\[\[(paper|fig):([\w-]+)\]\]', s["body"]):
            if (x[0]=='paper' and x[1] not in PAPERS) or (x[0]=='fig' and x[1] not in FIGS): errs.append(f"{L['id']} 步{i} 引用不存在 {x}")
        inl = re.findall(r'\[\[paper:([\w-]+)\]\]', s["body"]) + [FIGS[f]['paper'] for f in re.findall(r'\[\[fig:([\w-]+)\]\]', s["body"]) if f in FIGS]
        s["body"] = expand(s["body"])
        ev = EVID.get((L["id"], i))
        s["papers"] = sorted(set(re.findall(r'\[\[paper:([\w-]+)\]\]', ev or '')) | set(PAPERS[FIGS[f]['paper']] and FIGS[f]['paper'] for f in re.findall(r'\[\[fig:([\w-]+)\]\]', ev or '')))
        s["papers"] = sorted(set(s["papers"]) | set(inl))
        if ev: s["body"] = s["body"] + '<section class="evid"><h3>证据与文献</h3>' + expand(ev) + '</section>'
# --- 缩写检查
ELEM=set("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Ag Cd In Sn Sb I Xe Cs Ba W Pt Au Hg Pb Bi Ce Ru Rh Pd Mo".split())
def is_formula(tok):
    return re.fullmatch(r'(?:(?:%s)\d*)+' % '|'.join(sorted(ELEM, key=len, reverse=True)), tok) is not None
abbr_set = {a[0] for a in ABBR}
def plain(s): 
    s = re.sub(r'\$\$.*?\$\$|\$.*?\$', ' ', s, flags=re.S); s = re.sub(r'<[^>]+>', ' ', s); return _html.unescape(s)
alltext = ' '.join(plain(s["body"]) for L in LESSONS for s in L["steps"]) + ' '.join(plain(json.dumps(q, ensure_ascii=False)) for q in Q)
alltext += ' '.join(p["title"] + ' ' + p["full"] + ' ' + p["mastery"] for p in POINTS)
missing = set()
for tok in re.findall(r'(?<![A-Za-z0-9])([A-Z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*(?:[-/][A-Za-z0-9]+)*)', alltext):
    parts = re.split(r'[/]', tok)
    if all((x in abbr_set or is_formula(x) or re.fullmatch(r'[IVX]+', x) or x in ('KI','BY','NC','ND')) for x in parts if x): continue
    if tok in abbr_set or is_formula(tok) or re.fullmatch(r'[IVX]+', tok): continue
    if any(tok.startswith(a) for a in abbr_set if '-' in a): continue
    missing.add(tok)
IGNORE = {"LR2", "TBAClO4", "TBAPF6", "CuT2", "CuT", "ClO4", "OpenAlex", "Kd", "HCl", "BY-NC-ND", "PFASs", "ChemSusChem", "HA", "ES", "RCOO", "OH"}
missing -= IGNORE
if missing: print("缩写未收录：", sorted(missing))

if errs:
    print("\n".join(errs)); sys.exit(1)

# --- 公式内 < > 转换
def fix_math(s):
    if not isinstance(s, str): return s
    parts = re.split(r'(\$\$.*?\$\$)', s, flags=re.S)
    out = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out.append(part.replace('<', r'\lt ').replace('>', r'\gt ')); continue
        out.append(re.sub(r'\$(.+?)\$', lambda m: '$' + m.group(1).replace('<', r'\lt ').replace('>', r'\gt ') + '$', part, flags=re.S))
    return ''.join(out)
def walk(o):
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    if isinstance(o, list): return [walk(v) for v in o]
    return fix_math(o)
LESSONS = walk(LESSONS); Q = walk(Q)

# --- 题目分配到步骤
assigned = set()
for L in LESSONS:
    for s in L["steps"]:
        s["q"] = []
        for q in Q:
            if q["id"] in assigned: continue
            if q["points"] and all(x in s["points"] for x in q["points"]):
                s["q"].append(q["id"]); assigned.add(q["id"])
for q in Q:
    if q["id"] not in assigned: print("未分配到步骤的题：", q["id"])

# 知识点 → 课堂步骤
for p in POINTS: p["where"] = []
for L in LESSONS:
    for i, s in enumerate(L["steps"]):
        for x in s["points"]: pid[x]["where"].append([L["id"], i])

# --- 拓扑图（Graphviz dot）
mcolor = {m["id"]: m["color"] for m in MODULES}
def wrap(t, n=8):
    out, line = [], ""
    for ch in t:
        line += ch
        if len(line) >= n and ch not in "（(": out.append(line); line = ""
    if line: out.append(line)
    return "\\n".join(out)
dot = ['digraph G {', 'graph [rankdir=TB, nodesep=0.25, ranksep=0.42, bgcolor="transparent", pad=0.2];',
       'node [shape=box, style="rounded,filled", fontname="Noto Sans CJK SC", fontsize=11, margin="0.10,0.05", penwidth=1.2, color="#ffffff"];',
       'edge [color="#9aa5b1", arrowsize=0.6, penwidth=1.0];']
for p in POINTS:
    c = mcolor[p["module"]]
    dot.append(f'"{p["id"]}" [id="n_{p["id"]}", label="{p["no"]} {wrap(p["title"])}", fillcolor="{c}", fontcolor="#ffffff"];')
for p in POINTS:
    for e in p["pre"]:
        st = 'style=dashed' if e["kind"] == "soft" else ''
        dot.append(f'"{e["id"]}" -> "{p["id"]}" [id="e_{e["id"]}__{p["id"]}" {("," if st else "")}{st}];')
dot.append('}')
open("graph.dot", "w", encoding="utf-8").write("\n".join(dot))
svg = subprocess.run(["dot", "-Tsvg", "graph.dot"], capture_output=True, text=True, check=True).stdout
svg = svg[svg.find("<svg"):]
svg = re.sub(r'<svg width="[^"]+" height="[^"]+"', '<svg id="topo"', svg, count=1)
svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S)

# --- course.json
course = {"course": COURSE, "cats": CATS, "clusters": CLUSTERS, "modules": MODULES, "sources": SOURCES, "points": POINTS, "storyline": STORYLINE,
          "lessons": LESSONS, "lesson_label": LESSON_LABEL, "units": UNITS, "questions": Q,
          "glossary": [{"zh": a, "en": b, "def": c} for a, b, c in GLOSSARY] + [{"zh": f"{a}（{b}）", "en": c, "def": d, "abbr": a} for a, b, c, d in ABBR], "papers": PAPERS, "figs": FIGS, "route": ROUTE,
          "changelog": [{"date": "2026-11-29", "summary": "第一批：全路线拓扑图 + 第 0–5 课 + 方向 2 专题"}, {"date": "2026-11-29", "summary": "第二批：第 6–10 课（环境科学、降解原理进阶、技术路线全景、实验与测量、文献研读与研究设计），新增 12 篇论文卡片、2 张原图、46 道题"}, {"date": "2026-12-02", "summary": "内容增补：精读 Zotero 中新存的 8 篇全文，在第 4、5、6、8、9 课的 11 个步骤加入增补块，新增 3 张论文卡片、1 张原文图、6 道题，更正 5 处表述"}, {"date": "2026-11-29", "summary": "更新：知识点按两层能力聚类归类（8 个能力簇，归入基础知识 / 专精方向知识 / 研究方法 / 读文献能力 4 个大类），新增读文献能力模块（3 个知识点）；课堂支持方向键和屏幕方向键；修复拓扑图点击无反应，新增知识点搜索与跳转。现共 %d 个知识点、%d 道题" % (len(POINTS), len(Q))}],
          "course_notes": [{"date": "2026-11-29", "note": "学习者化学基础薄弱：先讲直觉与日常类比，每个化学术语首次出现时解释；研究方向 2（水相 Cu–LMCT）为重点，后续批次的讲解尽量与方向 2 建立联系。"}]}
os.makedirs("site/data", exist_ok=True)
json.dump(course, open("site/data/course.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

tpl = open("template.html", encoding="utf-8").read()
data_js = json.dumps(course, ensure_ascii=False).replace("</", "<\\/")
html = tpl.replace("/*__DATA__*/", data_js).replace("<!--__SVG__-->", svg)
open("site/index.html", "w", encoding="utf-8").write(html)
print("ok points", len(POINTS), "questions", len(Q), "html KB", len(html.encode()) // 1024)
