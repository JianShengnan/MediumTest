#!/usr/bin/env python3
"""u-028（初级/30-业务需求编写与实务，76页）产出构建脚本。

内容来源：对 work/u-028/grids/grid01..19.jpg（2×2 网格，Pn 为真实页码）的逐页视觉判定，
关键页/小字页用 work/u-028/pages/pNNN.jpg 单页复核。

中间产物（本脚本的输入）：
  work/u-028/admission_draft.json  逐页判定（76 行）
  work/u-028/kb_draft.json         知识点草稿
  work/u-028/q_draft.json          题目草稿

运行：python3 work/u-028/build_outputs.py
产出：admission/u-028.jsonl、knowledge/初级/u-028.md、questions/初级/u-028.jsonl、work/u-028/notes.md
"""
import json, os, re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-028'
LEVEL = '初级'
COURSE = '业务需求编写与实务'
PDF = 'pdfs/初级/30-业务需求编写与实务.pdf'
PAGES_TOTAL = 76
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'

WORK = f'work/{UNIT}'


def load(name):
    with open(f'{WORK}/{name}', encoding='utf-8') as f:
        return json.load(f)


ADMISSION = load('admission_draft.json')
KBS = load('kb_draft.json')
QUESTIONS = load('q_draft.json')


def build():
    # ---------- 1) admission ----------
    adm_lines = []
    for r in ADMISSION:
        row = {'unit_id': UNIT, 'page': r['page'], 'page_class': r['page_class'],
               'disposition': r['disposition'], 'reason': r['reason'],
               'model': MODEL, 'gate_version': GATE}
        if r['disposition'] == 'reject':
            row['reject_reason'] = r['reject_reason']
        adm_lines.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        f.write('\n'.join(adm_lines) + '\n')

    # ---------- 2) knowledge md ----------
    out = ['---',
           f'- unit_id: {UNIT}',
           f'- level: {LEVEL}',
           f'- course: {COURSE}',
           f'- source_pdf: {PDF}',
           f'- source_pages: [1, {PAGES_TOTAL}]',
           f'- extractor: {EXTOR}',
           f'- prompt_version: {PV}',
           f'- gate_version: {GATE}',
           f'- spec_version: {SPEC}',
           '---', '',
           f'# {COURSE} · 知识点', '']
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
    for i, q in enumerate(QUESTIONS, 1):
        qid = f'q-{UNIT}-{i:03d}'
        opts, ans = list(q['options']), q['answer']
        # 单选正确答案位置轮转，避免答案分布过于集中
        if q['qtype'] == 'single':
            k = single_i % 4
            single_i += 1
            if k:
                contents = [re.sub(r'^[A-D]\.\s*', '', o) for o in opts]
                n = len(contents)
                orig = ord(ans) - 65
                opts = [f"{chr(65 + j)}. {contents[(j + k) % n]}" for j in range(n)]
                ans = chr(65 + (orig - k) % n)
        row = {'id': qid, 'type': q['qtype'], 'course_id': UNIT, 'stem': q['stem'],
               'options': opts, 'answer': ans, 'explanation': q['explanation'],
               'difficulty': q['difficulty'], 'bloom': q['bloom'], 'origin': 'generated',
               'source_kb_id': q['kb'], 'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # ---------- 4) notes ----------
    disp_cnt, cls_cnt, qtype_cnt = {}, {}, {}
    for r in ADMISSION:
        disp_cnt[r['disposition']] = disp_cnt.get(r['disposition'], 0) + 1
        cls_cnt[r['page_class']] = cls_cnt.get(r['page_class'], 0) + 1
    for q in QUESTIONS:
        qtype_cnt[q['qtype']] = qtype_cnt.get(q['qtype'], 0) + 1
    kb_obj = sum(1 for k in KBS if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in KBS if k['disp'] == 'background')

    notes = [f'# {UNIT} {LEVEL}/30-业务需求编写与实务（{PAGES_TOTAL} 页）判定笔记', '',
             '来源：`work/u-028/grids/grid01..19.jpg` 逐页视觉复核（2×2 网格，Pn 为真实页码），'
             '关键页/小字页用 `work/u-028/pages/pNNN.jpg` 单页复核；生成脚本 `work/u-028/build_outputs.py`。', '',
             '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for r in ADMISSION:
        extra = f"（{r['reject_reason']}）" if r['disposition'] == 'reject' else ''
        notes.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {r['reason']}{extra} |")
    notes += ['',
              f"页判定统计：共 {len(ADMISSION)} 页；keep {disp_cnt.get('keep', 0)}、"
              f"background {disp_cnt.get('background', 0)}、reject {disp_cnt.get('reject', 0)}、"
              f"review {disp_cnt.get('review', 0)}。", '',
              'page_class 分布：' + '、'.join(f'{k} {v}' for k, v in sorted(cls_cnt.items(), key=lambda x: -x[1])) + '。', '',
              f'知识点 {len(KBS)} 条：kb-u-028-001 至 kb-u-028-{len(KBS):03d}；'
              f'其中 keep+objective {kb_obj} 条、background {kb_bg} 条。', '',
              f"题目 {len(QUESTIONS)} 道：single {qtype_cnt.get('single', 0)}、"
              f"multi {qtype_cnt.get('multi', 0)}、judge {qtype_cnt.get('judge', 0)}；"
              '全部关联 keep+objective 知识点，单知识点最多 2 题，总题数 ≤50。', '',
              '判定说明：',
              '- 封面/课程介绍/大纲/目录/过渡/结束页（p1-4、p9、p17、p38、p69、p70、p76）按 COVER_TOC 拒绝。',
              '- 模板字段填写说明与操作指引页（p19-22、p28、p30-31、p34-37、p57-59）按 OPERATION_STEPS 拒绝；'
              '界面/渠道部署与界面要素模板截图页（p29）按 UI_SCREENSHOT 拒绝。',
              '- 混合页（p15、p41-68 编写实例介绍页）只抽取"编写要点"中的一般性理论结论，'
              '示例数据、字段样例、界面截图一律不抽取；p23 架构映射图为截图，仅抽取公共能力"准入类/评价类"一般性结论。',
              '- p8（行内推进历程会议时间）、p71-75（"十五五"课题发展目标/量化指标/19项任务）时效性强，按 background 保留，禁止进入题库通道。',
              '- 所有 keep/background 页均由知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中；'
              'verified 一律 false，待人工复核。']
    with open(f'{WORK}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')

    print(f'admission: {len(adm_lines)} 行；知识点: {len(KBS)} 条；题目: {len(QUESTIONS)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
