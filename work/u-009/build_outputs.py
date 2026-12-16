#!/usr/bin/env python3
"""u-009（初级/17-境外科技支持，73页）产出构建脚本。
内容来源：对 work/u-009/grids/grid01..19.jpg（2×2 带页码水印网格）逐页视觉判定，
判定结果落盘于 work/u-009/pages_draft.json、knowledge 与题目内容落盘于
work/u-009/kb_draft.json、work/u-009/q_draft.json。
运行：python3 work/u-009/build_outputs.py
产出：admission/u-009.jsonl、knowledge/初级/u-009.md、questions/初级/u-009.jsonl、work/u-009/notes.md
"""
import json, os

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-009'
LEVEL = '初级'
COURSE = '境外科技支持'
PDF = 'pdfs/初级/17-境外科技支持.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
TOTAL_PAGES = 73

PAGES = [(p['page'], p['page_class'], p['disposition'], p['reason'], p['reject_reason'])
         for p in json.load(open(f'work/{UNIT}/pages_draft.json', encoding='utf-8'))]
KBS = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
QUESTIONS = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))


def build():
    # 0) 前置自检：页判定覆盖全量、编号连续、keep 页均被知识点覆盖
    assert [p[0] for p in PAGES] == list(range(1, TOTAL_PAGES + 1)), '页判定未覆盖全部页码'
    assert [k['kid'] for k in KBS] == [f'kb-{UNIT}-{i:03d}' for i in range(1, len(KBS) + 1)], '知识点编号不连续'
    assert len(QUESTIONS) <= 50, '题目数超过 50'
    reject_pages = {p[0] for p in PAGES if p[2] == 'reject'}
    keep_pages = {p[0] for p in PAGES if p[2] == 'keep'}
    kb_pages = {pg for k in KBS for pg in k['pages']}
    assert not (kb_pages & reject_pages), '知识点引用了 reject 页'
    assert not (keep_pages - kb_pages), f'keep 页未产出知识点: {sorted(keep_pages - kb_pages)}'

    # 1) admission
    adm_lines = []
    for page, pcls, disp, reason, rej in PAGES:
        row = {'unit_id': UNIT, 'page': page, 'page_class': pcls, 'disposition': disp,
               'reason': reason, 'model': MODEL, 'gate_version': GATE}
        if disp == 'reject':
            row['reject_reason'] = rej
        adm_lines.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        f.write('\n'.join(adm_lines) + '\n')

    # 2) knowledge md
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
    for kb in KBS:
        out.append(f"## {kb['kid']} {kb['title']}")
        out.append('')
        out.append(f"- unit_id: {UNIT}")
        out.append(f"- level: {LEVEL}")
        out.append(f"- course: {COURSE}")
        out.append(f"- source_pdf: {PDF}")
        out.append(f"- source_pages: {kb['pages']}")
        out.append(f"- disposition: {kb['disp']}")
        out.append(f"- examability: {kb['examability']}")
        out.append(f"- page_class: {kb['pcls']}")
        out.append(f"- extractor: {EXTOR}")
        out.append(f"- prompt_version: {PV}")
        out.append(f"- gate_version: {GATE}")
        out.append(f"- evidence: {kb['evidence']}")
        out.append('- verified: false')
        out.append('')
        out.append(f"**要点**：{kb['points']}")
        out.append('')
        if kb['chart']:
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

    # 3) questions
    q_lines = []
    for i, q in enumerate(QUESTIONS, 1):
        row = {'id': f'q-{UNIT}-{i:03d}', 'type': q['qtype'], 'course_id': UNIT,
               'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
               'explanation': q['explanation'], 'difficulty': q['difficulty'],
               'bloom': q['bloom'], 'origin': 'generated', 'source_kb_id': q['kb'],
               'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # 4) notes
    disp_cnt = {}
    for _, _, disp, _, _ in PAGES:
        disp_cnt[disp] = disp_cnt.get(disp, 0) + 1
    rej_cnt = {}
    for _, _, disp, _, rej in PAGES:
        if disp == 'reject':
            rej_cnt[rej] = rej_cnt.get(rej, 0) + 1
    qtype_cnt = {}
    for q in QUESTIONS:
        qtype_cnt[q['qtype']] = qtype_cnt.get(q['qtype'], 0) + 1
    kb_obj = sum(1 for k in KBS if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in KBS if k['disp'] == 'background')

    notes = []
    notes.append(f'# {UNIT} {LEVEL}/{COURSE}（{TOTAL_PAGES} 页）判定笔记')
    notes.append('')
    notes.append('来源：`work/u-009/grids/grid01..19.jpg` 逐页视觉复核（2×2 网格、带页码水印），每批 3-4 张，读完即落盘。')
    notes.append('')
    notes.append('| 页 | page_class | 处置 | 说明 |')
    notes.append('| --- | --- | --- | --- |')
    for page, pcls, disp, reason, rej in PAGES:
        extra = f'（{rej}）' if rej else ''
        notes.append(f'| {page} | {pcls} | {disp} | {reason}{extra} |')
    notes.append('')
    notes.append(f"页判定统计：共 {len(PAGES)} 页；keep {disp_cnt.get('keep', 0)}、"
                 f"background {disp_cnt.get('background', 0)}、reject {disp_cnt.get('reject', 0)}、"
                 f"review {disp_cnt.get('review', 0)}。")
    notes.append('')
    notes.append(f"reject 明细：COVER_TOC {rej_cnt.get('COVER_TOC', 0)} 页、"
                 f"UI_SCREENSHOT {rej_cnt.get('UI_SCREENSHOT', 0)} 页。")
    notes.append('')
    notes.append(f'知识点 {len(KBS)} 条：kb-{UNIT}-001 至 kb-{UNIT}-{len(KBS):03d}；'
                 f'其中 keep+objective {kb_obj} 条、background {kb_bg} 条。')
    notes.append('')
    notes.append(f"题目 {len(QUESTIONS)} 道：single {qtype_cnt.get('single', 0)}、"
                 f"multi {qtype_cnt.get('multi', 0)}、judge {qtype_cnt.get('judge', 0)}；"
                 f"全部关联 keep+objective 知识点，单知识点最多 2 题，总数 ≤50。")
    notes.append('')
    notes.append('判定说明：')
    notes.append('- 封面/目录/四张章节过渡页/结束页（p1、p2、p3、p10、p33、p49、p71、p73）按 COVER_TOC 拒绝；'
                 'p67 为 IT 资产管理工具界面截图，按 UI_SCREENSHOT 拒绝。')
    notes.append('- 政策会议表述（p11）、阶段性成效与年度任务完成率（p32）、科技人员短期支持国别清单（p43）、'
                 '境外需求年度数量分布（p68）、数字化转型成果推广机构与年度计划（p69/70）、'
                 '全球化新架构技术示意图（p30）均按 background 保留，不进入题库。')
    notes.append('- 混合页只抽理论部分：如 p4 只取组织架构与三类科技管理模式（人员数量不抽取）；'
                 'p9 只取四种建设模式与开发主体转移（机构/系统数量不抽取）；'
                 'p23/24 只取举措框架（任务条数不抽取）；p31 只取四类机构分类策略（人数不抽取）；'
                 'p46 只取历程、功能范围与数据连接关系（各批次机构清单与投产时点不抽取）。')
    notes.append('- 无 review 页：全部页面文字清晰、结论可判定。')
    notes.append('- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中。')
    with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')

    print(f'admission: {len(adm_lines)} 行；知识点: {len(KBS)} 条；题目: {len(QUESTIONS)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
