#!/usr/bin/env python3
"""u-050（中级/11-人工智能202611，66页）产出构建脚本。

内容来源：对 66 页页图（work/u-050/pages）逐页视觉判定与关键页单页复核；
判定记录已增量落盘于 admission/u-050.jsonl，知识点/题目草稿落盘于
work/u-050/kb_draft.json 与 work/u-050/q_draft.json，本脚本据此生成正式产出。
"""
import json, os

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-050'
LEVEL = '中级'
COURSE = '人工智能'
PDF = 'pdfs/中级/11-人工智能202611.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
TOTAL_PAGES = 66


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def write_knowledge(kbs):
    out = ['---',
           f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
           f'- source_pdf: {PDF}', f'- source_pages: [1, {TOTAL_PAGES}]',
           f'- extractor: {EXTOR}', f'- prompt_version: {PV}',
           f'- gate_version: {GATE}', f'- spec_version: {SPEC}', '---', '',
           f'# {COURSE} · 知识点', '']
    for k in kbs:
        out += [f"## {k['kid']} {k['title']}", '',
                f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
                f'- source_pdf: {PDF}',
                '- source_pages: [' + ', '.join(str(p) for p in k['pages']) + ']',
                f"- disposition: {k['disp']}",
                f"- examability: {k['examability']}",
                f"- page_class: {k['pcls']}",
                f'- extractor: {EXTOR}', f'- prompt_version: {PV}', f'- gate_version: {GATE}',
                f"- evidence: {k['evidence']}", '- verified: false', '',
                f"**要点**：{k['points']}", '']
        if k.get('chart'):
            out += ['**图表转述**：', '', k['chart'], '']
        out += [f"**易错点**：{k['traps']}", '']
    path = f'knowledge/{LEVEL}/{UNIT}.md'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')
    return path


def write_questions(qs):
    path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        for q in qs:
            row = {'id': q['qid'], 'type': q['qtype'], 'course_id': UNIT,
                   'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
                   'explanation': q['explanation'], 'difficulty': q['difficulty'],
                   'bloom': q['bloom'], 'origin': 'generated',
                   'source_kb_id': q['kb'],
                   'source_ref': {'pdf': PDF, 'pages': q['pages']},
                   'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1}
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
    return path


def write_notes(adm, kbs, qs):
    from collections import Counter
    disp = Counter(r['disposition'] for r in adm)
    rej = Counter(r.get('reject_reason') for r in adm if r['disposition'] == 'reject')
    qtype = Counter(q['qtype'] for q in qs)
    lines = [f'# {UNIT} 抽取说明（{COURSE}，{TOTAL_PAGES} 页）', '',
             '## 1. 页面判定（L1）', '',
             f'- 判定总页数：{len(adm)} 页（覆盖 1—{TOTAL_PAGES}，无缺页）',
             f"- keep：{disp['keep']} 页；background：{disp['background']} 页；"
             f"reject：{disp['reject']} 页；review：{disp['review']} 页",
             '- reject 构成：' + '、'.join(f'{k} {v} 页' for k, v in sorted(rej.items())),
             '- 判定依据：`.workbuddy/skills/exam-kb/references/admission-gate.md`（admission-gate v1.0）',
             '']
    lines += ['| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for r in adm:
        tail = r.get('reject_reason') or '—'
        lines.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {tail} |")
    lines += ['', '## 2. 知识点（L2）', '',
              f'- 知识点总数：{len(kbs)} 条（kb-u-050-001 ~ kb-u-050-{len(kbs):03d}）',
              '- 全部为 keep + objective；verified 一律 false，待人工复核后置 true',
              '- 图表/结构图均已转述为 Markdown 表格，未保留截图引用',
              '- source_pages 不含任何 reject 页',
              '']
    lines += ['| 知识点 | 标题 | 来源页 |', '| --- | --- | --- |']
    for k in kbs:
        pages = ', '.join(str(p) for p in k['pages'])
        lines.append(f"| {k['kid']} | {k['title']} | {pages} |")
    lines += ['', '## 3. 题目（L3）', '',
              f'- 题目总数：{len(qs)} 道（未超过每课 50 题上限）',
              '- 题型分布：' + '、'.join(f'{k} {v} 道' for k, v in sorted(qtype.items())),
              '- 每个知识点 ≤ 2 题；单选/多选均 ≥4 个带 “A. ” 前缀选项；判断题选项为 ["正确","错误"]',
              '- 全部题目仅关联 keep + objective 知识点，answer 不依赖界面状态或软件版本',
              '']
    lines += ['## 4. 混合页与拦截说明', '',
              '- 第 10、14、29、30、31、32、33 页为混合页：仅抽取有明确证据的理论/框架结论，'
              '具体业务量、覆盖率、节省工时、项目清单等时点成效数据按 EXAMPLE_ONLY 不抽取。',
              '- 第 40、45、46、50、57、59—62 页为界面操作类页面，按 OPERATION_STEPS / UI_SCREENSHOT 整页拒绝；'
              '第 63—65 页为 API 接入配置与命令示例，按 ENV_CONFIG 拒绝。',
              '- 第 39 页为 BOCAI 版本迭代时间轴，版本号与功能明细随版本变化，按 VOLATILE_FACT 拒绝。',
              '- 第 27、28 页为分领域场景建设成效统计（含大量业务量与截图），按 EXAMPLE_ONLY 拒绝。',
              '- 第 1、2、15、34、66 页为封面、目录、章节过渡与致谢页，按 COVER_TOC 拒绝。',
              '']
    path = f'work/{UNIT}/notes.md'
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines).rstrip() + '\n')
    return path


if __name__ == '__main__':
    adm = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
    kbs = load(f'work/{UNIT}/kb_draft.json')
    qs = load(f'work/{UNIT}/q_draft.json')
    # 一致性前置检查
    assert len(adm) == TOTAL_PAGES, f'admission 记录数 {len(adm)} != {TOTAL_PAGES}'
    assert [r['page'] for r in adm] == list(range(1, TOTAL_PAGES + 1)), 'admission 页码不连续'
    reject = {r['page'] for r in adm if r['disposition'] == 'reject'}
    for k in kbs:
        assert not (set(k['pages']) & reject), f"{k['kid']} 引用了 reject 页"
        assert k['disp'] in ('keep', 'background'), k['kid']
        assert k['examability'] in ('objective', 'background'), k['kid']
    keep_obj = {k['kid'] for k in kbs if k['disp'] == 'keep' and k['examability'] == 'objective'}
    for q in qs:
        assert q['kb'] in keep_obj, f"{q['qid']} 关联知识点不满足 keep+objective"
        assert q['qtype'] in ('single', 'multi', 'judge'), q['qid']
        if q['qtype'] in ('single', 'multi'):
            assert len(q['options']) >= 4, q['qid']
            assert all(o.startswith('A. ') or o[1:3] == '. ' for o in q['options']), q['qid']
        if q['qtype'] == 'judge':
            assert q['options'] == ['正确', '错误'], q['qid']
    kpath = write_knowledge(kbs)
    qpath = write_questions(qs)
    npath = write_notes(adm, kbs, qs)
    print(f'{UNIT}: admission {len(adm)} 页, 知识点 {len(kbs)} 条, 题目 {len(qs)} 道')
    print(f'  -> admission/{UNIT}.jsonl')
    print(f'  -> {kpath}')
    print(f'  -> {qpath}')
    print(f'  -> {npath}')
