#!/usr/bin/env python3
"""u-048（中级/1-中级-必修-商业银行基础业务概论20250611，120页）产出构建脚本。
内容来源：对 120 页页图（work/u-048/grids 30 个网格）的逐页视觉判定与关键页复核，
增量落盘于 work/u-048/batches/b01..b28.json，合并为 kb_draft.json / q_draft.json / admission/u-048.jsonl。
本脚本负责：重排编号 → 生成 knowledge/中级/u-048.md、questions/中级/u-048.jsonl、
admission/u-048.jsonl（按页码排序）与 work/u-048/notes.md。
"""
import json, os, re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-048'
LEVEL = '中级'
COURSE = '商业银行基础业务概论'
PDF = 'pdfs/中级/1-中级-必修-商业银行基础业务概论20250611.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
W = 'work/u-048'

kb = json.load(open(f'{W}/kb_draft.json', encoding='utf-8'))
qs = json.load(open(f'{W}/q_selected.json', encoding='utf-8'))
adm = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
adm.sort(key=lambda r: r['page'])

# ---------- 1. admission（按页排序重写） ----------
with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
    for r in adm:
        row = {'unit_id': UNIT, 'page': r['page'], 'page_class': r['page_class'],
               'disposition': r['disposition'], 'reason': r['reason'],
               'model': EXTOR, 'gate_version': GATE}
        if r['disposition'] == 'reject':
            row['reject_reason'] = r['reject_reason']
        f.write(json.dumps(row, ensure_ascii=False) + '\n')

# ---------- 2. 知识点编号重排（连续） ----------
for i, e in enumerate(kb, 1):
    e['kid_new'] = f'kb-{UNIT}-{i:03d}'
map_kid = {e['kid']: e['kid_new'] for e in kb}

# ---------- 3. knowledge MD ----------
lines = ['---',
         f'- unit_id: {UNIT}',
         f'- level: {LEVEL}',
         f'- course: {COURSE}',
         f'- source_pdf: {PDF}',
         f'- source_pages: [1, {max(r["page"] for r in adm)}]',
         f'- extractor: {EXTOR}',
         f'- prompt_version: {PV}',
         f'- gate_version: {GATE}',
         f'- spec_version: {SPEC}',
         '---', '',
         f'# {COURSE}（{LEVEL}）· 知识点', '']
for e in kb:
    lines += [f'## {e["kid_new"]} {e["title"]}', '',
              f'- unit_id: {UNIT}',
              f'- level: {LEVEL}',
              f'- course: {COURSE}',
              f'- source_pdf: {PDF}',
              f'- source_pages: [{", ".join(str(p) for p in e["pages"])}]',
              f'- disposition: {e["disp"]}',
              f'- examability: {e["examability"]}',
              f'- page_class: {e["pcls"]}',
              f'- extractor: {EXTOR}',
              f'- prompt_version: {PV}',
              f'- gate_version: {GATE}',
              f'- evidence: {e["evidence"]}',
              '- verified: false', '',
              f'**要点**：{e["points"]}', '',
              '**图表转述**：', '', e['chart'], '',
              f'**易错点**：{e["traps"]}', '']
os.makedirs(f'knowledge/{LEVEL}', exist_ok=True)
open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8').write('\n'.join(lines))

# ---------- 4. questions JSONL（编号连续重排） ----------
with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
    for i, q in enumerate(qs, 1):
        row = {'id': f'q-{UNIT}-{i:03d}', 'type': q['qtype'], 'course_id': UNIT,
               'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
               'explanation': q['explanation'], 'difficulty': q['difficulty'],
               'bloom': q['bloom'], 'origin': 'generated',
               'source_kb_id': map_kid[q['kb']],
               'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1}
        f.write(json.dumps(row, ensure_ascii=False) + '\n')

# ---------- 5. notes.md ----------
from collections import Counter
disp = Counter(r['disposition'] for r in adm)
pcls = Counter(r['page_class'] for r in adm)
qtype = Counter(q['qtype'] for q in qs)
rej = [r for r in adm if r['disposition'] == 'reject']
bg = [r for r in adm if r['disposition'] == 'background']
notes = [f'# {UNIT} 抽取笔记（{COURSE}，120 页）', '',
         '## 判定统计', '',
         f'- 页面总数：{len(adm)}；keep {disp["keep"]} / background {disp["background"]} / reject {disp["reject"]} / review {disp.get("review", 0)}',
         f'- 知识点：{len(kb)} 条（keep {sum(1 for e in kb if e["disp"] == "keep")}，background {sum(1 for e in kb if e["disp"] == "background")}）',
         f'- 题目：{len(qs)} 题（single {qtype["single"]} / multi {qtype["multi"]} / judge {qtype["judge"]}），覆盖 {len({q["kb"] for q in qs})} 个知识点，每知识点 ≤1 题',
         '', '## 页面判定要点', '',
         '- 结构：课程介绍与 5 个目录/过渡页（p1-3、28、46、85、98、119-120）按 COVER_TOC 拒绝；p37 账户延伸服务产品名录仅作背景。',
         '- 混合页（p14、18、34、42、58、61、76）为「行内业务示例」页，仅抽取其中的标准定义、制度事实与流程环节，页面中的示例性金额/客户名称不作知识点。',
         '- p76 收单业务流程（市场调查、上门营销、签约等）属操作细节，未抽取。', '',
         '## 拒绝页清单', '']
for r in rej:
    notes.append(f'- p{r["page"]}（{r["page_class"]}，{r["reject_reason"]}）：{r["reason"]}')
notes += ['', '## 背景页', '']
for r in bg:
    notes.append(f'- p{r["page"]}（{r["page_class"]}）：{r["reason"]}')
notes += ['', '## page_class 分布', '',
          '| page_class | 页数 |', '| --- | --- |']
for k2, v in pcls.most_common():
    notes.append(f'| {k2} | {v} |')
notes += ['', '## 章节覆盖（知识点 → 页码）', '']
chap = {}
for e in kb:
    p = e['pages'][0]
    if p <= 27:
        c = '一、公司金融业务'
    elif p <= 45:
        c = '二、贸易金融业务'
    elif p <= 84:
        c = '三、个人金融业务'
    elif p <= 97:
        c = '四、投资银行与资产管理'
    else:
        c = '五、经营风险管理'
    chap.setdefault(c, []).append(e['kid_new'])
for c, ids in chap.items():
    notes.append(f'- {c}：{len(ids)} 条（{ids[0]} ~ {ids[-1]}）')
notes += ['', '## 出题说明', '',
          '- 仅对 disposition=keep 且 examability=objective 的知识点出题；每知识点取 1 题，全单元共 50 题（上限非配额下限，已按知识点重要性均匀抽样）。',
          '- 干扰项取自同章节同域概念（如协定存款/协议存款、贴现/福费廷、I/II/III 类户、表内/表外授信等）。',
          '- 图表（知识框架思维导图、产品体系图、风险对应表、划分标准表）全部转为 Markdown 表格，未保留截图引用。', '']
open(f'{W}/notes.md', 'w', encoding='utf-8').write('\n'.join(notes))

print(f'kb={len(kb)} q={len(qs)} adm={len(adm)} reject={disp["reject"]} background={disp["background"]}')
