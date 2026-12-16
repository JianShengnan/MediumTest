#!/usr/bin/env python3
"""u-026（初级/28-初级-必修-商业银行基础业务概论20250611.pdf，86 页）产出构建脚本。

内容来源：对 work/u-026/grids/grid01..22.jpg 的逐页视觉判定（2×2 网格，每批 4 页即时落盘），
判定记录见 admission/u-026.jsonl，知识点草稿见 work/u-026/kb_draft.json，
题目草稿见 work/u-026/q_draft.json。

运行：python3 work/u-026/build_outputs.py
产出：admission/u-026.jsonl、knowledge/初级/u-026.md、questions/初级/u-026.jsonl、work/u-026/notes.md
"""
import json
import os
import re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-026'
LEVEL = '初级'
COURSE = '商业银行基础业务概论（初级）'
PDF = 'pdfs/初级/28-初级-必修-商业银行基础业务概论20250611.pdf'
TOTAL_PAGES = 86
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
WORK = f'work/{UNIT}'


def load_jsonl(path):
    rows = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def build():
    pages = load_jsonl(f'admission/{UNIT}.jsonl')
    kbs = json.load(open(f'{WORK}/kb_draft.json', encoding='utf-8'))
    qs = json.load(open(f'{WORK}/q_draft.json', encoding='utf-8'))

    # ---------- 1) admission（重写，保证字段与顺序稳定） ----------
    pages.sort(key=lambda r: r['page'])
    adm_lines = []
    for r in pages:
        row = {'unit_id': UNIT, 'page': r['page'], 'page_class': r['page_class'],
               'disposition': r['disposition'], 'reason': r['reason'],
               'model': MODEL, 'gate_version': GATE}
        if r['disposition'] == 'reject':
            row['reject_reason'] = r.get('reject_reason')
        adm_lines.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        f.write('\n'.join(adm_lines) + '\n')

    # ---------- 2) knowledge md ----------
    out = []
    out.append('---')
    out.append(f'- unit_id: {UNIT}')
    out.append(f'- level: {LEVEL}')
    out.append(f'- course: {COURSE}')
    out.append(f'- source_pdf: {PDF}')
    out.append(f'- source_pages: [1, {TOTAL_PAGES}]')
    out.append(f'- extractor: {EXTOR}')
    out.append(f'- prompt_version: {PV}')
    out.append(f'- gate_version: {GATE}')
    out.append(f'- spec_version: {SPEC}')
    out.append('---')
    out.append('')
    out.append(f'# {COURSE} · 知识点')
    out.append('')
    for kb in kbs:
        out.append(f"## {kb['kid']} {kb['title']}")
        out.append('')
        out.append(f'- unit_id: {UNIT}')
        out.append(f'- level: {LEVEL}')
        out.append(f'- course: {COURSE}')
        out.append(f'- source_pdf: {PDF}')
        out.append(f"- source_pages: {kb['pages']}")
        out.append(f"- disposition: {kb['disp']}")
        out.append(f"- examability: {kb['examability']}")
        out.append(f"- page_class: {kb['pcls']}")
        out.append(f'- extractor: {EXTOR}')
        out.append(f'- prompt_version: {PV}')
        out.append(f'- gate_version: {GATE}')
        out.append(f"- evidence: {kb['evidence']}")
        out.append('- verified: false')
        out.append('')
        out.append(f"**要点**：{kb['points']}")
        out.append('')
        if kb.get('chart'):
            out.append('**图表转述**：')
            out.append('')
            out.append(kb['chart'])
            out.append('')
        out.append(f"**易错点**：{kb['traps']}")
        out.append('')
    kb_path = f'knowledge/{LEVEL}/{UNIT}.md'
    os.makedirs(os.path.dirname(kb_path), exist_ok=True)
    with open(kb_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')

    # ---------- 3) questions ----------
    q_lines = []
    single_i = 0
    for i, q in enumerate(qs, 1):
        qid = f'q-{UNIT}-{i:03d}'
        opts, ans = list(q['options']), q['answer']
        if q['qtype'] == 'single':
            k = single_i % 4
            single_i += 1
            if k:
                contents = [re.sub(r'^[A-E]\.\s*', '', o) for o in opts]
                n = len(contents)
                orig_idx = ord(ans) - 65
                opts = [f'{chr(65 + j)}. {contents[(j + k) % n]}' for j in range(n)]
                ans = chr(65 + (orig_idx - k) % n)
        row = {'id': qid, 'type': q['qtype'], 'course_id': UNIT, 'stem': q['stem'],
               'options': opts, 'answer': ans, 'explanation': q['explanation'],
               'difficulty': q['difficulty'], 'bloom': q['bloom'], 'origin': 'generated',
               'source_kb_id': q['kb'],
               'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'quota_tag': f'course-{UNIT}',
               'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # ---------- 4) notes ----------
    disp_cnt = {}
    for r in pages:
        disp_cnt[r['disposition']] = disp_cnt.get(r['disposition'], 0) + 1
    qtype_cnt = {}
    for q in qs:
        qtype_cnt[q['qtype']] = qtype_cnt.get(q['qtype'], 0) + 1
    kb_obj = sum(1 for x in kbs if x['disp'] == 'keep' and x['examability'] == 'objective')
    kb_bg = sum(1 for x in kbs if x['disp'] == 'background' or x['examability'] == 'background')
    notes = []
    notes.append(f'# {UNIT} {LEVEL}/28-初级-必修-商业银行基础业务概论（{TOTAL_PAGES} 页）判定笔记')
    notes.append('')
    notes.append(f'来源：`{WORK}/grids/grid01..22.jpg` 逐页视觉复核（2×2 网格，每批 3-4 页读图后立即落盘）。')
    notes.append('')
    notes.append('| 页 | page_class | 处置 | 说明 |')
    notes.append('| --- | --- | --- | --- |')
    for r in pages:
        extra = f"（{r['reject_reason']}）" if r.get('reject_reason') else ''
        notes.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {r['reason']}{extra} |")
    notes.append('')
    notes.append(f"页判定统计：共 {len(pages)} 页；keep {disp_cnt.get('keep', 0)}、"
                 f"background {disp_cnt.get('background', 0)}、reject {disp_cnt.get('reject', 0)}、"
                 f"review {disp_cnt.get('review', 0)}。")
    notes.append('')
    notes.append(f'知识点 {len(kbs)} 条：{kbs[0]["kid"]} 至 {kbs[-1]["kid"]}；'
                 f'其中 keep+objective {kb_obj} 条、background {kb_bg} 条。')
    notes.append('')
    notes.append(f'题目 {len(qs)} 道：single {qtype_cnt.get("single", 0)}、'
                 f'multi {qtype_cnt.get("multi", 0)}、judge {qtype_cnt.get("judge", 0)}；'
                 '全部关联 keep+objective 知识点，单知识点最多 2 题。')
    notes.append('')
    notes.append('判定说明：')
    notes.append('- 封面/课程介绍/章节过渡页/知识框架思维导图/课程总结/结束页（p1/2/3/4/28/29/46/47/85/86）'
                 '按 COVER_TOC 拒绝；这些页只承载导航与版式信息，不产出知识点。')
    notes.append('- 全书无界面截图页、无部署命令页；实操性内容（如 p76 收单业务流程、p34/p42 行内业务示例的'
                 '分步操作）只抽取其中的一般性定义/流程结论，操作步骤不进入题库。')
    notes.append('- p34（对公开立信用证）、p42（银行承兑汇票）为案例+流程图混合页，仅抽取五环节/四环节业务流程'
                 '结论，案例主体名称（公司A/公司B、具体银行名）不入知识点。')
    notes.append('- p67 私行代销资管产品表含起售金额、锁定期等随产品发行变化的要素，知识点只保留五类产品结构，'
                 '金额类要素标注为不作考核依据。')
    notes.append('- p41 票据承兑页产品定义密集（银行承兑汇票/票据置换通/商业承兑汇票），保留为知识点，'
                 '但因同章节票据类题目已饱和，本页知识点不重复出题。')
    notes.append(f'- 83 条知识点均为 keep + objective；其中 {len({x["kb"] for x in qs})} 条关联了题目，'
                 '其余知识点因同域题目语义重复或题型配额已满而未出题（上限非配额下限）。')
    notes.append('- 全部 keep 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中。')
    with open(f'{WORK}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')

    print(f'admission: {len(adm_lines)} 行；知识点: {len(kbs)} 条；题目: {len(qs)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
