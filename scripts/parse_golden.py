#!/usr/bin/env python3
"""A06: 解析 7 份来源练习题 → golden_raw.jsonl + 核对报告。

题目格式（实测）：`单选题(2分) N、 题干` / `A.xxx` / `正确答案：X` / `试题解析：...`
噪声：网页页眉页脚、侧栏页码列。字形：PDF 提取含 CJK 部首变体，NFKC 规范化。
"""
import pdfplumber, json, re, os, logging, unicodedata, collections
logging.disable(logging.CRITICAL)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

NOISE_PAT = [
    re.compile(r'中银研修云平台\s*-\s*学员端'),
    re.compile(r'index\.html#'),
    re.compile(r'^\d{4}/\d{1,2}/\d{1,2}\s+\d{1,2}:\d{2}'),
    re.compile(r'^\d{1,3}/\d{1,2}\s*$'),          # 页脚 1/13
    re.compile(r'^[\d\s]+$'),                      # 侧栏页码列
    re.compile(r'^请输入关键词'),
    re.compile(r'^(首页|课程|培训|考试|专栏|专题|专业序列|学习专区|案例中心|活动|原创课程|百科|我的)'),
    re.compile(r'^(全部试题|只看|总题目|总分|答对|答错|未答|得分|已完成|未完成|已加入错题|交卷时间)'),
    re.compile(r'^(您的答案|加入错题集|正确|错误)$'),
]

Q_PAT = re.compile(r'(单选题|多选题|判断题)\((\d+)分\)\s*(\d+)[、.]\s*')
OPT_PAT = re.compile(r'^([A-H])[.、．]\s*(.*)$')
ANS_PAT = re.compile(r'^正确答案[:：]\s*(.+)$')
EXP_PAT = re.compile(r'^试题解析[:：]\s*(.+)$')
# 混入题干的侧栏噪声（页码三连列、状态列、孤立题型标签）
STEM_NOISE = [
    re.compile(r'全部\s*正确\s*错?'),
    re.compile(r'(?<!\S)\d{1,3}(\s+\d{1,3})+\s*(判断题|单选题|多选题)?\s*$'),
    re.compile(r'^(判断题|单选题|多选题)$'),
]

def clean_stem(s):
    for p in STEM_NOISE:
        s = p.sub('', s)
    return s.strip()

def clean_line(line):
    line = unicodedata.normalize('NFKC', line)
    return line.strip()

def is_noise(line):
    return any(p.search(line) for p in NOISE_PAT)

def parse_file(path):
    with pdfplumber.open(path) as pdf:
        raw = '\n'.join((p.extract_text() or '') for p in pdf.pages)
    lines = []
    for ln in raw.split('\n'):
        ln = clean_line(ln)
        if not ln or is_noise(ln):
            continue
        lines.append(ln)
    text = '\n'.join(lines)
    # 按题目起点切分
    marks = list(Q_PAT.finditer(text))
    qs = []
    for i, m in enumerate(marks):
        seg = text[m.end(): marks[i+1].start() if i+1 < len(marks) else len(text)]
        qtype_full, score, num = m.group(1), int(m.group(2)), int(m.group(3))
        stem_lines, opts, ans, exp, course = [], {}, None, None, None
        for ln in seg.split('\n'):
            am = ANS_PAT.match(ln)
            em = EXP_PAT.match(ln)
            om = OPT_PAT.match(ln)
            if am:
                ans = re.sub(r'\s+', '', am.group(1).strip())
            elif em:
                exp = em.group(1).strip()
                cm = re.match(r'《(.+?)》第?(\d+)章', exp)
                if cm:
                    course = {'course': cm.group(1), 'chapter': int(cm.group(2))}
                else:
                    sm = re.match(r'^(第[一二三四五六七八九十\d]+[章节])$', exp)
                    if sm:
                        course = {'course': None, 'section': sm.group(1)}
            elif om and ans is None and exp is None:
                body = om.group(2).strip()
                # 剥离重复字母前缀（如 "A.A. 整合" → "整合"）
                body = re.sub(r'^([A-H])[.、．]\s*', '', body).strip()
                opts[om.group(1)] = body
            elif ans is None and exp is None and not ln.startswith('您的答案'):
                stem_lines.append(ln)
        t = {'单选题': 'single', '多选题': 'multi', '判断题': 'judge'}[qtype_full]
        qs.append({'no': num, 'type': t, 'score': score,
                   'stem': clean_stem(' '.join(stem_lines).strip()),
                   'options': opts, 'answer': ans, 'explanation': exp,
                   'course': course})
    return qs

def norm_stem(s):
    return re.sub(r'[\s，。、（）()：:？?“”"\']', '', s)

os.makedirs('questions/golden/quarantine', exist_ok=True)
all_q, report = [], []
for gid, path in [(r['unit_id'], r['path']) for r in map(json.loads, open('manifest.jsonl', encoding='utf-8')) if r['role'] == 'golden_set']:
    qs = parse_file(path)
    ok, quarantine = [], []
    for q in qs:
        q['source_gid'] = gid
        q['source_pdf'] = path
        problems = []
        q['has_explanation'] = q['explanation'] is not None   # 缺解析仅标记，不隔离（源文件差异）
        if q['answer'] is None:
            problems.append('缺正确答案')
        if q['type'] in ('single', 'multi'):
            if len(q['options']) < 2:
                problems.append(f"选项不足({len(q['options'])})")
            if q['type'] == 'single' and q['answer'] and q['answer'] not in q['options'] and len(q['answer']) == 1:
                problems.append(f"答案{q['answer']}不在选项中")
            if q['type'] == 'multi' and q['answer']:
                bad = [c for c in q['answer'] if c not in q['options']]
                if bad:
                    problems.append(f"答案含非法选项{bad}")
        else:
            if q['answer'] not in ('正确', '错误'):
                problems.append(f"判断题答案非法({q['answer']})")
        (quarantine if problems else ok).append({**q, 'problems': problems})
    # 简单查重（跨文件累积）
    for q in ok:
        q['stem_key'] = norm_stem(q['stem'])[:60]
    all_q.extend(ok)
    type_c = collections.Counter(q['type'] for q in qs)
    report.append((gid, path, len(qs), dict(type_c), len(ok), len(quarantine),
                   [p['problems'] for p in quarantine]))

seen = {}
dup_count = 0
for q in all_q:
    key = q['stem_key']
    if key in seen:
        q['duplicate_of'] = seen[key][0]
        dup_count += 1
    else:
        seen[key] = (q['source_gid'], q['no'])

with open('questions/golden/golden_raw.jsonl', 'w', encoding='utf-8') as f:
    for i, q in enumerate(all_q, 1):
        q['golden_id'] = 'q-golden-%03d' % i
        f.write(json.dumps(q, ensure_ascii=False) + '\n')

print('=== A06 解析报告 ===')
tot_ok = 0
for gid, path, n, tc, ok, quar, probs in report:
    tot_ok += ok
    print(f'{gid} {os.path.basename(path):22s} 解析 {n:2d} 题 {tc} 合格 {ok:2d} 隔离 {quar}')
    for p in probs:
        print('    隔离原因:', p)
ans_c = collections.Counter(q['answer'] for q in all_q if q['type'] == 'judge')
no_exp = sum(1 for q in all_q if not q.get('has_explanation'))
print(f'\n合格题合计 {tot_ok}/350（其中 {no_exp} 题源文件无解析，已标记 has_explanation=false）')
print(f'隔离 {len(all_q)} 之外： Quarantine 题不计入 raw；跨文件重复标记 {dup_count} 题（保留首现）')
course_ok = sum(1 for q in all_q if q.get('course') and q['course'].get('course'))
section_only = sum(1 for q in all_q if q.get('course') and not q['course'].get('course'))
print(f'课程归属：完整《课程》+章 {course_ok}，仅章节定位 {section_only}，缺失 {tot_ok-course_ok-section_only}（course=null，待归属核实）')
print('判断题答案分布:', dict(ans_c))
