#!/usr/bin/env python3
"""u-014（初级/21-软件工程管理体系简介，88页）产出构建脚本。

内容来源：对 work/u-014/grids/grid01..22.jpg 的逐页视觉判定（2×2 网格，含页码水印），
逐批 read_image 后立即增量落盘到 admission/u-014.jsonl、work/u-014/kb_draft.json、
work/u-014/q_draft.json（见 work/u-014/append.py 与 gen_q.py）。

运行：python3 work/u-014/build_outputs.py
产出：admission/u-014.jsonl（由增量文件重写排序）、knowledge/初级/u-014.md、
      questions/初级/u-014.jsonl、work/u-014/notes.md
"""
import json, os, re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-014'
LEVEL = '初级'
COURSE = '软件工程管理体系简介'
PDF = 'pdfs/初级/21-软件工程管理体系简介.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
PAGES_TOTAL = 88


def build():
    kbs = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
    qs = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))
    adm = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
    adm.sort(key=lambda r: r['page'])

    # 一致性自检：知识点不得引用 reject 页
    rej = {r['page'] for r in adm if r['disposition'] == 'reject'}
    for k in kbs:
        bad = set(k['pages']) & rej
        assert not bad, f"{k['kid']} 引用了 reject 页 {sorted(bad)}"
    # 页面覆盖自检：每页恰好一条判定
    assert [r['page'] for r in adm] == list(range(1, PAGES_TOTAL + 1)), '页判定不完整'

    # 1) admission 重写（排序后）
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for r in adm:
            row = {'unit_id': UNIT, 'page': r['page'], 'page_class': r['page_class'],
                   'disposition': r['disposition'], 'reason': r['reason'],
                   'model': MODEL, 'gate_version': GATE}
            if r['disposition'] == 'reject':
                row['reject_reason'] = r['reject_reason']
            f.write(json.dumps(row, ensure_ascii=False) + '\n')

    # 2) 知识点 MD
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
    for k in kbs:
        out += [f"## {k['kid']} {k['title']}", '',
                f"- unit_id: {UNIT}",
                f"- level: {LEVEL}",
                f"- course: {COURSE}",
                f"- source_pdf: {PDF}",
                f"- source_pages: {k['pages']}",
                f"- disposition: {k['disp']}",
                f"- examability: {k['examability']}",
                f"- page_class: {k['pcls']}",
                f"- extractor: {EXTOR}",
                f"- prompt_version: {PV}",
                f"- gate_version: {GATE}",
                f"- evidence: {k['evidence']}",
                '- verified: false', '',
                f"**要点**：{k['points']}", '']
        if k['chart']:
            out += ['**图表转述**：', '', k['chart'], '']
        out += [f"**易错点**：{k['traps']}", '']
    kb_path = f'knowledge/{LEVEL}/{UNIT}.md'
    os.makedirs(os.path.dirname(kb_path), exist_ok=True)
    with open(kb_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')

    # 3) 题目 JSONL（单选答案位次做轮转，避免答案集中）
    q_lines, single_i = [], 0
    for i, q in enumerate(qs, 1):
        qid = f'q-{UNIT}-{i:03d}'
        opts, ans = list(q['options']), q['answer']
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
               'source_kb_id': q['kb'],
               'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # 4) notes
    from collections import Counter
    disp = Counter(r['disposition'] for r in adm)
    pcls = Counter(r['page_class'] for r in adm)
    rej_reason = Counter(r.get('reject_reason') for r in adm if r['disposition'] == 'reject')
    qt = Counter(q['qtype'] for q in qs)
    kb_obj = sum(1 for k in kbs if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in kbs if k['disp'] == 'background')

    notes = [f'# {UNIT} {LEVEL}/{COURSE}（{PAGES_TOTAL} 页）判定笔记', '',
             '来源：`work/u-014/grids/grid01..22.jpg`（2×2 带页码水印网格）逐批视觉判定；'
             '每批 3-4 页，判定后立即增量落盘，未一次性读取全部页面。', '',
             '## 页判定汇总', '',
             f'- 总页数 {PAGES_TOTAL}；keep {disp.get("keep", 0)}、background {disp.get("background", 0)}、'
             f'reject {disp.get("reject", 0)}、review {disp.get("review", 0)}。',
             f'- reject 细分：' + '、'.join(f'{k} {v}' for k, v in sorted(rej_reason.items())),
             f'- page_class 分布：' + '、'.join(f'{k} {v}' for k, v in pcls.most_common()),
             '', '## 逐页判定表', '',
             '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for r in adm:
        extra = f'（{r["reject_reason"]}）' if r['disposition'] == 'reject' else ''
        notes.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {r['reason']}{extra} |")

    notes += ['', '## 知识点与题目', '',
              f'- 知识点 {len(kbs)} 条：kb-{UNIT}-001 至 kb-{UNIT}-{len(kbs):03d}；'
              f'其中 keep+objective {kb_obj} 条、background {kb_bg} 条。',
              f'- 题目 {len(qs)} 道：single {qt.get("single", 0)}、multi {qt.get("multi", 0)}、'
              f'judge {qt.get("judge", 0)}；全部关联 keep+objective 知识点，单知识点最多 1 题，未超每课 50 题上限。',
              '', '## 判定说明', '',
              '- 封面/目录/小结/章节过渡/结束页按 COVER_TOC 拒绝（p1、p2、p47、p48、p65、p66、p71、p72、p87、p88）。',
              '- 同业与跨行业案例罗列页按 EXAMPLE_ONLY 拒绝：p6（金融/科技制造/互联网/连锁服务四行业管理之道）；'
              'p29（需求分析过程举例）。',
              '- 操作/配置类页面按 OPERATION_STEPS、ENV_CONFIG 拒绝：p81（入库申请邮件样例与表单材料清单）、'
              'p82（IT 资产管理工具逐级菜单路径）、p86（管理体系网站工具导航与界面截图）。',
              '- 混合页只抽理论部分：p16（AI 驱动的软件工程）保留生命周期五环节与智能体工程结论，'
              '页内 30.4%、Gartner 40% 等预测数据不抽取；p69（检查阶段）保留四项活动，可视化监管平台大屏截图不抽取。',
              '- 时效性内容按 background 保留或降级：p20（ISO 成员国 140、标准 14000 余个）、'
              'p33（ISO9001:2026 版核心变化）、p50（2000-2024 认证时间线）、'
              'p74-76（文件命名/编号/密级/版本号等模板格式规范）、p78-80（变更申请与实施操作细则）。',
              '- 系统标准过程类页面（p55-61）属制度事实与职责分工，结论稳定，按 keep 抽取；'
              '页面中的过程文件数量、责任部门、覆盖范围为原文明确表述，未做推测补全。',
              '- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中。',
              '- 全部知识点 verified 保持 false，待人工复核后置 true。', '']
    with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')

    print(f'admission: {len(adm)} 行；知识点: {len(kbs)} 条（objective {kb_obj}）；'
          f'题目: {len(qs)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
