# -*- coding: utf-8 -*-
import json, re, subprocess, sys, os, datetime
sys.path.insert(0, os.path.dirname(__file__))
from c_points import COURSE, MODULES, SOURCES, POINTS, STORYLINE, GLOSSARY, ROUTE, CATS, CLUSTERS
from c_lessons1 import L0, L1, L2, L3
from c_lessons2 import L4, L5, LR2
from c_questions import Q

LESSONS = [L0, L1, L2, L3, L4, L5, LR2]
LESSON_LABEL = {"L0": "第 0 课", "L1": "第 1 课", "L2": "第 2 课", "L3": "第 3 课", "L4": "第 4 课", "L5": "第 5 课", "LR2": "方向 2 专题"}
UNITS = [
 {"name": "定向", "cat": "base", "lessons": ["L0"]},
 {"name": "化学基础速补", "cat": "base", "lessons": ["L1", "L2", "L3"]},
 {"name": "有机氟化学", "cat": "base", "lessons": ["L4"]},
 {"name": "TFA 环境科学", "cat": "base", "lessons": [], "pending": "来源、大气生成、迁移与毒理（下一批）"},
 {"name": "降解化学原理", "cat": "base", "lessons": ["L5"], "pending": "活性物种、动力学进阶、电化学（下一批）"},
 {"name": "方法精读", "cat": "spec", "lessons": [], "pending": "水合电子、BDD、电子束、水热、分离浓缩（下一批）"},
 {"name": "研究方向 2", "cat": "spec", "lessons": ["LR2"]},
 {"name": "分析与实验", "cat": "method", "lessons": [], "pending": "IC、¹⁹F NMR、GC-MS、氟平衡、HF 安全（下一批）"},
 {"name": "研究设计", "cat": "method", "lessons": [], "pending": "找空白与一页纸计划（下一批）"},
 {"name": "读文献能力", "cat": "lit", "lessons": [], "pending": "检索与管理、论文结构、证据强度、精读表（下一批）"},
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
          "glossary": [{"zh": a, "en": b, "def": c} for a, b, c in GLOSSARY], "route": ROUTE,
          "changelog": [{"date": "2026-11-29", "summary": "第一批：全路线拓扑图 + 第 0–5 课 + 方向 2 专题"}, {"date": "2026-11-29", "summary": "更新：知识点按两层能力聚类归类（8 个能力簇，归入基础知识 / 专精方向知识 / 研究方法 / 读文献能力 4 个大类），新增读文献能力模块（3 个知识点）；课堂支持方向键和屏幕方向键；修复拓扑图点击无反应，新增知识点搜索与跳转。现共 %d 个知识点、%d 道题" % (len(POINTS), len(Q))}],
          "course_notes": [{"date": "2026-11-29", "note": "学习者化学基础薄弱：先讲直觉与日常类比，每个化学术语首次出现时解释；研究方向 2（水相 Cu–LMCT）为重点，后续批次的讲解尽量与方向 2 建立联系。"}]}
os.makedirs("site/data", exist_ok=True)
json.dump(course, open("site/data/course.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

tpl = open("template.html", encoding="utf-8").read()
data_js = json.dumps(course, ensure_ascii=False).replace("</", "<\\/")
html = tpl.replace("/*__DATA__*/", data_js).replace("<!--__SVG__-->", svg)
open("site/index.html", "w", encoding="utf-8").write(html)
print("ok points", len(POINTS), "questions", len(Q), "html KB", len(html.encode()) // 1024)
