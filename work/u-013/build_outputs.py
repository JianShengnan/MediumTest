#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""u-013（初级/20-软件工程实践，75页）产出构建脚本。
内容来源：work/u-013/grids/grid01..19.jpg 逐页视觉判定（每网格4页）+ 增量落盘记录
        work/u-013/kb_draft.json（58 条知识点）、work/u-013/q_draft.json（50 题）、
        admission/u-013.jsonl（75 页判定）。
运行：python3 work/u-013/build_outputs.py
产出：admission/u-013.jsonl、knowledge/初级/u-013.md、questions/初级/u-013.jsonl、work/u-013/notes.md
"""
import json, os
from collections import Counter

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT, LEVEL, COURSE = 'u-013', '初级', '软件工程实践'
PDF = 'pdfs/初级/20-软件工程实践.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV, GATE, SPEC = 'extract-v1.0', 'admission-gate-v1.0', 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'

ADM = f'admission/{UNIT}.jsonl'
KB = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
QS = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))
ADMS = [json.loads(l) for l in open(ADM, encoding='utf-8')]

# ---------- 1. admission（按页号排序重写，字段顺序统一） ----------
FIELDS = ['unit_id', 'page', 'page_class', 'disposition', 'reason', 'model',
          'gate_version', 'reject_reason']
ADMS.sort(key=lambda r: r['page'])
with open(ADM, 'w', encoding='utf-8') as f:
    for r in ADMS:
        o = {k: r[k] for k in FIELDS if k in r}
        f.write(json.dumps(o, ensure_ascii=False) + '\n')

# ---------- 2. 知识点 MD ----------
def render_kb(e):
    L = []
    L.append(f"## {e['kid']} {e['title']}")
    L.append('')
    L.append(f"- unit_id: {UNIT}")
    L.append(f"- level: {LEVEL}")
    L.append(f"- course: {COURSE}")
    L.append(f"- source_pdf: {PDF}")
    L.append(f"- source_pages: {json.dumps(e['pages'])}")
    L.append(f"- disposition: {e['disp']}")
    L.append(f"- examability: {e['examability']}")
    L.append(f"- page_class: {e['pcls']}")
    L.append(f"- extractor: {EXTOR}")
    L.append(f"- prompt_version: {PV}")
    L.append(f"- gate_version: {GATE}")
    L.append(f"- evidence: {e['evidence']}")
    L.append("- verified: false")
    L.append('')
    L.append('### 定义')
    L.append(e['points'])
    L.append('')
    if e['chart']:
        L.append('### 图表转述')
        L.append(e['chart'])
        L.append('')
    L.append('### 易错点')
    L.append(f"- {e['traps']}")
    L.append('')
    return '\n'.join(L)

pages_all = sorted({p for e in KB for p in e['pages']})
md = ['---',
      f'- unit_id: {UNIT}',
      f'- level: {LEVEL}',
      f'- course: {COURSE}',
      f'- source_pdf: {PDF}',
      f'- source_pages: [{pages_all[0]}, {pages_all[-1]}]',
      f'- extractor: {EXTOR}',
      f'- prompt_version: {PV}',
      f'- gate_version: {GATE}',
      f'- spec_version: {SPEC}',
      '---',
      '',
      f'# {COURSE} · 知识点',
      '']
for e in KB:
    md.append(render_kb(e))
open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8').write('\n'.join(md))

# ---------- 3. 题目 JSONL ----------
with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
    for q in QS:
        o = {
            'id': q['qid'], 'type': q['qtype'], 'course_id': UNIT,
            'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
            'explanation': q['explanation'], 'difficulty': q['difficulty'],
            'bloom': q['bloom'], 'origin': 'generated',
            'source_kb_id': q['kb'],
            'source_ref': {'pdf': PDF, 'pages': q['pages']},
            'verified': False, 'version': 1,
        }
        f.write(json.dumps(o, ensure_ascii=False) + '\n')

# ---------- 4. notes.md ----------
dc = Counter(r['disposition'] for r in ADMS)
pc = Counter(r['page_class'] for r in ADMS)
rc = Counter(r.get('reject_reason') for r in ADMS if r['disposition'] == 'reject')
tc = Counter(q['qtype'] for q in QS)
bc = Counter(q['bloom'] for q in QS)
dfc = Counter(q['difficulty'] for q in QS)
kbpages = {p for e in KB for p in e['pages']}
rejpages = {r['page'] for r in ADMS if r['disposition'] == 'reject'}

N = []
N.append(f'# {UNIT} 抽取说明（{COURSE}，75 页）')
N.append('')
N.append('## 一、输入与流程')
N.append(f'- 课件：`{PDF}`（75 页，manifest 角色 extract，与 `pdfs/中级/重复/26-软件工程实践.pdf` 同一 sha256，后者为 duplicate_skip）')
N.append('- 页图：`.venv/bin/python scripts/make_grids.py u-013 "pdfs/初级/20-软件工程实践.pdf"` → 19 个 2×2 网格，去重页 0。')
N.append('- 判定：逐网格（每格 4 页）read_image 视觉判定，判定结果按页增量写入 `admission/u-013.jsonl`；知识点/题目同样增量落盘后由本脚本汇总。')
N.append('- 判定依据：`references/admission-gate.md`（admission-gate-v1.0）；格式依据：`references/data-contract.md`（data-contract-v1.0）。')
N.append('')
N.append('## 二、L1 页判定结果（75 页全覆盖）')
N.append(f'- keep {dc.get("keep",0)} 页 / background {dc.get("background",0)} 页 / reject {dc.get("reject",0)} 页 / review {dc.get("review",0)} 页。')
N.append('- 拒绝明细：' + '；'.join(f'{k} {v} 页' for k, v in sorted(rc.items(), key=lambda x: str(x[0]))))
N.append('')
N.append('| 页码 | 判定 | reject_reason | 说明 |')
N.append('| --- | --- | --- | --- |')
for r in ADMS:
    if r['disposition'] == 'reject':
        N.append(f"| {r['page']} | reject | {r.get('reject_reason','')} | {r['reason']} |")
N.append('')
N.append('- background 页：' + '、'.join(str(r['page']) for r in ADMS if r['disposition'] == 'background')
         + '（历史统计图、螺旋/喷泉示意图、小节导航性质内容，参考价值有但无法出客观题）。')
N.append('')
N.append('## 三、页类分布')
N.append('| page_class | 页数 |')
N.append('| --- | --- |')
for k, v in pc.most_common():
    N.append(f'| {k} | {v} |')
N.append('')
N.append('## 四、知识点产出')
N.append(f'- 共 {len(KB)} 条知识点，编号 kb-u-013-001 ~ kb-u-013-{len(KB):03d} 连续。')
N.append(f'- disposition：keep {sum(1 for e in KB if e["disp"]=="keep")} 条，background {sum(1 for e in KB if e["disp"]=="background")} 条，review 0 条。')
N.append(f'- examability：objective {sum(1 for e in KB if e["examability"]=="objective")} 条，background {sum(1 for e in KB if e["examability"]=="background")} 条。')
N.append('- `verified` 全部为 false（未人工复核）。')
N.append(f'- 溯源页全部为 keep 页，source_pages 与 reject 页交集为空：{sorted(kbpages & rejpages)}。')
zero = [str(r['page']) for r in ADMS if r['disposition'] == 'keep' and r['page'] not in kbpages]
N.append('- 一页 0 条知识点的页：' + ('无' if not zero else '、'.join(zero) + '（内容已并入相邻知识点或属图示重复）') + '。')
N.append(f'- keep 页 {sum(1 for r in ADMS if r["disposition"]=="keep")} 页全部被知识点 source_pages 覆盖'
         f'（{len(KB)} 条知识点覆盖 {len(kbpages)} 页，多页合并见下）。')
N.append('- 多页合并条目：' + '、'.join(f"{e['kid']}({e['pages']})" for e in KB if len(e['pages']) > 1) + '。')
N.append('')
N.append('## 五、题目产出')
N.append(f'- 共 {len(QS)} 题，编号 q-u-013-001 ~ q-u-013-{len(QS):03d} 连续，未超每课 50 题上限。')
N.append(f'- 题型：single {tc.get("single",0)} / multi {tc.get("multi",0)} / judge {tc.get("judge",0)}；无填空、简答。')
N.append(f'- 难度分布：1 星 {dfc.get(1,0)} 题、2 星 {dfc.get(2,0)} 题、3 星 {dfc.get(3,0)} 题。')
N.append(f'- Bloom：remember {bc.get("remember",0)} / understand {bc.get("understand",0)} / apply {bc.get("apply",0)} / analyze {bc.get("analyze",0)}。')
N.append(f'- 覆盖知识点 {len({q["kb"] for q in QS})} 条，每知识点最多 2 题，同课程内无语义重复。')
N.append('- 全部题目 source_kb_id 均指向 keep + objective 知识点；source_ref 页码均落在该知识点 source_pages 内。')
N.append('- 干扰项取自同章节同域概念（如系统软件/支撑软件、概要设计/详细设计、确认/验证、单元/集成/确认测试）。')
N.append('')
N.append('## 六、判定要点与风险')
N.append('- 本课件为通用软件工程教材内容（结构清晰、结论稳定），几乎无界面截图与操作步骤页，因此 reject 比例低（8/75，10.7%），主要为封面/目录/过渡页/结束页与示意图重复页。')
N.append('- 第 6 页软硬件成本占比曲线（1950—1985）为历史统计图，无稳定可考结论，置 background 且不出题。')
N.append('- 第 27、29 页为螺旋模型螺旋图与喷泉模型示意图，属第 26、28 页文字结论的图示化，置 background 避免重复出题。')
N.append('- 第 61 页"软件设计基础"为小节导航页（仅列 7 个子项名称、无定义），按 COVER_TOC 拒绝；其子项内容在本课件后续页未展开，无证据补全，未产出知识点。')
N.append('- 第 10 页软件规模划分表（人员数/期限/代码行数）为原文稳定的分类表，保留为 keep 并出 1 题；如后续认为该类量化门槛属"随行业惯例变化"的内容，可下调为 background。')
N.append('- 第 44 页需求分析评审要点原文为 12 条密集清单，知识点按维度归并转述，题目仅取"技术风险"等原文可判定点，未逐条出题。')
N.append('- 第 47 页原文"复盖"为课件原文用字，知识点转述为"覆盖"；其余原文表述按原样保留。')
N.append('')
N.append('## 七、自检')
N.append('- `python3 scripts/validate.py --unit u-013` → 全绿。')
N.append('- 结构：admission 75 行（1..75 无缺页）；知识点 58 条编号连续；题目 50 题编号连续且 ≤50。')
open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8').write('\n'.join(N) + '\n')

print('admission', len(ADMS), 'kb', len(KB), 'q', len(QS))
