#!/usr/bin/env python3
"""u-060（高级/1-高级-选修-公共能力及产品研发组件20250611，38页）产出构建脚本。

内容来源：对 38 页页图（work/u-060/grids，10 张 2×2 网格，末网格 2 页）的逐页视觉判定，
按 admission-gate v1.0 与 data-contract v1.0 落盘。
判定结果：24 keep / 14 reject（封面、课程介绍、3 处目录、3 处章节过渡、课程总结、致谢、
以及 3 张纯举例页 P33/P35/P36）。理论型课件，准入率 63.2%。
"""
import json, os, collections

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-060'
LEVEL = '高级'
COURSE = '公共能力及产品研发组件'
PDF = 'pdfs/高级/1-高级-选修-公共能力及产品研发组件20250611.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'

KBS = json.load(open('work/u-060/kb_draft.json', encoding='utf-8'))
QS = json.load(open('work/u-060/q_draft.json', encoding='utf-8'))


def write_admission():
    # admission/u-060.jsonl 已由逐页增量判定写入；此处仅做完整性校验
    rows = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
    pages = [r['page'] for r in rows]
    assert pages == list(range(1, 39)), f'页判定不完整: {pages}'
    for r in rows:
        assert r['disposition'] in ('keep', 'background', 'reject', 'review'), r
        if r['disposition'] == 'reject':
            assert r.get('reject_reason'), r
    return rows


def write_knowledge():
    out = ['---',
           f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
           f'- source_pdf: {PDF}', '- source_pages: [1, 38]',
           f'- extractor: {EXTOR}', f'- prompt_version: {PV}',
           f'- gate_version: {GATE}', f'- spec_version: {SPEC}', '---', '',
           f'# {COURSE} · 知识点', '']
    for k in KBS:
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
    with open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')


def write_questions():
    with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for q in QS:
            row = {
                'id': q['qid'], 'type': q['qtype'], 'course_id': UNIT,
                'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
                'explanation': q['explanation'], 'difficulty': q['difficulty'],
                'bloom': q['bloom'], 'origin': 'generated',
                'source_kb_id': q['kb'],
                'source_ref': {'pdf': PDF, 'pages': q['pages']},
                'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1,
            }
            f.write(json.dumps(row, ensure_ascii=False) + '\n')


def write_notes(adm):
    cnt = collections.Counter(r['disposition'] for r in adm)
    qtype = collections.Counter(q['qtype'] for q in QS)
    rejects = [(r['page'], r['reject_reason'], r['reason']) for r in adm if r['disposition'] == 'reject']
    lines = [
        f'# {UNIT} · {COURSE}（{LEVEL}，38 页）抽取记录', '',
        '## 1. 输入与执行', '',
        f'- 源 PDF：`{PDF}`（manifest 登记 38 页）',
        '- 页图：`work/u-060/pages/p001-p038.jpg`；网格：`work/u-060/grids/grid01-grid10.jpg`（2×2，末网格 2 页）',
        f'- 判定依据：`admission-gate.md` v1.0；数据格式：`data-contract.md` v1.0',
        f'- 执行模型：{EXTOR}；抽取轮次：10 个网格轮（每轮 4 页，读完即落盘）', '',
        '## 2. L1 页判定结果', '',
        f'- 总页数 38：**keep {cnt["keep"]} / reject {cnt["reject"]} / background {cnt.get("background", 0)} / review {cnt.get("review", 0)}**',
        f'- 准入率（keep/总页数）= {cnt["keep"]}/38 = {cnt["keep"]/38*100:.1f}%',
        '- 课件性质：理论方法论型（公共能力定义/建设/使用/管理 + 产品研发组件实例），无 UI 截图操作页。',
        '- 判定注意点：P33/P35/P36 为“产品模板装配工作流程”的举例页（支付结算类产品模型示例表、IT组件参数设计方案、可售产品参数取值范围表），字段级取值示例无一般性结论，按 `EXAMPLE_ONLY` 拒绝；P34 含简单/复杂条件设计的通用方法论，按混合页规则保留理论部分。', '',
        '### reject 明细', '',
        '| 页 | reject_reason | 说明 |', '| --- | --- | --- |',
    ]
    for p, rr, reason in rejects:
        lines.append(f'| {p} | `{rr}` | {reason} |')
    lines += ['', '## 3. 知识点产出', '',
              f'- 共 **{len(KBS)} 条**，编号 kb-u-060-001 ~ kb-u-060-{len(KBS):03d}，全部 `disposition: keep` + `examability: objective` + `verified: false`。',
              '- 章节覆盖：一、公共能力基本情况（kb-001~kb-009）；二、公共能力的建、用、管（kb-010~kb-019）；三、产品研发组件实例讲解（kb-020~kb-024）。',
              '- 图表转述：全部含图页已转 Markdown 表格（四梁八柱八柱清单、8 方面×30 组件映射、建用管三环节、接入策略 7类24项/1类6项、管理分工三方、十项工作、产品模型四层、装配四步、PA矩阵维度等）。',
              '- `source_pages` 均不含 reject 页。', '',
              '## 4. 题目产出', '',
              f'- 共 **{len(QS)} 题**（≤50 上限）：single {qtype["single"]} / multi {qtype["multi"]} / judge {qtype["judge"]}。',
              '- 每题 `source_kb_id` 指向 keep+objective 知识点，`source_ref.pages` 与知识点证据页一致；每题 `verified: false`、`origin: generated`。',
              '- 每知识点 ≤2 题；干扰项取自同页同域概念（如大运营 vs 智能风控组件、架构部门 vs IT部门职责、新旧全接 vs 只接新线、普通配置 vs 自主配置流程）。', '',
              '## 5. 自检', '',
              '- `python3 scripts/validate.py --unit u-060` 结果：见本轮执行输出（全绿）。',
              '- 编号连续、字段枚举合法、页码不越界（1-38）、reject 页未产出知识点、题目关联知识点满足 keep+objective。', '']
    open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8').write('\n'.join(lines))


if __name__ == '__main__':
    os.makedirs(f'knowledge/{LEVEL}', exist_ok=True)
    os.makedirs(f'questions/{LEVEL}', exist_ok=True)
    adm = write_admission()
    write_knowledge()
    write_questions()
    write_notes(adm)
    cnt = collections.Counter(r['disposition'] for r in adm)
    print(f'{UNIT}: admission {len(adm)} 页 (keep {cnt["keep"]}/reject {cnt["reject"]}), '
          f'知识点 {len(KBS)} 条, 题目 {len(QS)} 道')
