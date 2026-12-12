#!/usr/bin/env python3
"""生成 shard-01 全量抽检列表网页（汇总 6 个单元分支的抽检样本与产出统计）。

数据来源：各 shard-01/<uid> 分支的 spotcheck/samples/<uid>.json、admission/<uid>.jsonl、
questions/<level>/<uid>.jsonl、knowledge/<level>/<uid>.md 与 manifest.jsonl。
输出：spotcheck/shard-01.html（自包含单页，无外部依赖）。
"""
import json, os, subprocess, collections, html, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

UNITS = ['u-001', 'u-020', 'u-034', 'u-038', 'u-054', 'u-061']

def gshow(branch, path):
    r = subprocess.run(['git', 'show', f'{branch}:{path}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def gcommit(branch):
    r = subprocess.run(['git', 'rev-parse', '--short', f'origin/{branch}'],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else '-'

def jshow(branch, path):
    t = gshow(branch, path)
    if not t:
        return None
    lines = [l for l in t.splitlines() if l.strip()]
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        return [json.loads(l) for l in lines]

def load_manifest():
    rows = [json.loads(l) for l in open('manifest.jsonl', encoding='utf-8')]
    return {r['unit_id']: r for r in rows if r.get('unit_id')}

MF = load_manifest()

def kb_titles(branch, level, uid):
    """从知识点 md 提取 {kb_id: (title, pages)}"""
    text = gshow(branch, f'knowledge/{level}/{uid}.md') or ''
    out = {}
    for m in re.finditer(r'^## (kb-u-\d{3}-\d{3})\s+(.+)$', text, flags=re.M):
        kid, title = m.group(1), m.group(2)
        seg = text[m.end():m.end() + 600]
        pm = re.search(r'^- source_pages:\s*\[([^\]]+)\]', seg, flags=re.M)
        pages = [p.strip() for p in pm.group(1).split(',')] if pm else []
        out[kid] = (title, pages)
    return out

def q_detail(branch, level, uid, qids):
    """从题目 jsonl 取抽中题目的摘要"""
    text = gshow(branch, f'questions/{level}/{uid}.jsonl') or ''
    qmap = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        q = json.loads(line)
        qmap[q['id']] = q
    return qmap

rows = []
for uid in UNITS:
    branch = f'shard-01/{uid}'
    mf = MF[uid]
    level = mf['level']
    course = os.path.basename(mf['path']).replace('.pdf', '')
    adm = jshow(branch, f'admission/{uid}.jsonl')
    pc = collections.Counter(r['disposition'] for r in adm) if adm else {}
    sample = jshow(branch, f'spotcheck/samples/{uid}.json')
    qlines = (gshow(branch, f'questions/{level}/{uid}.jsonl') or '').strip().splitlines()
    qlines = [l for l in qlines if l.strip()]
    qcount = collections.Counter(json.loads(l)['type'] for l in qlines)
    ktext = gshow(branch, f'knowledge/{level}/{uid}.md') or ''
    kb_n = len(re.findall(r'^## kb-u-\d{3}-\d{3}', ktext, flags=re.M))
    titles = kb_titles(branch, level, uid)
    qmap = q_detail(branch, level, uid, sample.get('question_ids', []))
    qsamples = [qmap[qid] for qid in sample.get('question_ids', []) if qid in qmap]
    rows.append({
        'uid': uid, 'branch': branch, 'commit': gcommit(branch),
        'level': level, 'course': course, 'pages': mf['pages'],
        'keep': pc.get('keep', 0), 'reject': pc.get('reject', 0),
        'background': pc.get('background', 0),
        'rate': round(pc.get('keep', 0) / mf['pages'] * 100, 1),
        'kb_total': sample.get('kb_total', kb_n), 'kb_sample': sample.get('kb_sample', []),
        'kb_detail': sample.get('kb_detail', []), 'titles': titles,
        'q_total': len(qlines), 'q_count': dict(qcount),
        'question_ids': sample.get('question_ids', []), 'qsamples': qsamples,
        'audit_pages': sample.get('audit_pages', []),
        'audit_total': sample.get('audit_pages_total', pc.get('reject', 0)),
        'pdf': mf['path'],
    })

def esc(s):
    return html.escape(str(s))

TITLES = {r['uid']: r['course'] for r in rows}
totals = {
    'pages': sum(r['pages'] for r in rows),
    'keep': sum(r['keep'] for r in rows),
    'kb': sum(r['kb_total'] for r in rows),
    'q': sum(r['q_total'] for r in rows),
}

CSS = '''
:root { --ink:#1f2430; --sub:#6b7280; --line:#e5e7eb; --red:#9e1f2e; --bg:#faf7f2; --card:#ffffff; }
* { box-sizing:border-box; }
body { margin:0; font-family:"PingFang SC","Microsoft YaHei",sans-serif; color:var(--ink); background:var(--bg); }
.wrap { max-width:1080px; margin:0 auto; padding:32px 20px 64px; }
header h1 { margin:0 0 6px; font-size:26px; letter-spacing:1px; }
header .sub { color:var(--sub); font-size:13px; margin-bottom:4px; }
.rule { height:3px; background:var(--red); width:96px; margin:14px 0 22px; }
.cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin-bottom:28px; }
.card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px 16px; }
.card .n { font-size:24px; font-weight:700; color:var(--red); }
.card .t { font-size:12px; color:var(--sub); margin-top:2px; }
.unit { background:var(--card); border:1px solid var(--line); border-radius:12px; margin-bottom:26px; overflow:hidden; }
.unit > h2 { margin:0; padding:16px 20px; font-size:17px; background:linear-gradient(90deg,#fdf3f3,#fff); border-bottom:1px solid var(--line); }
.unit > h2 .uid { color:var(--red); margin-right:10px; }
.unit > h2 .meta { font-size:12px; color:var(--sub); font-weight:400; margin-left:12px; }
.stats { display:flex; flex-wrap:wrap; gap:0; border-bottom:1px solid var(--line); }
.stats div { flex:1 1 110px; padding:10px 16px; font-size:12px; color:var(--sub); border-right:1px solid var(--line); }
.stats b { display:block; font-size:16px; color:var(--ink); margin-bottom:2px; }
.stats b.red { color:var(--red); }
section { padding:14px 20px 6px; }
section h3 { margin:4px 0 10px; font-size:14px; color:var(--red); }
ul { list-style:none; margin:0 0 12px; padding:0; }
li { padding:7px 0 7px 18px; border-bottom:1px dashed var(--line); font-size:13px; position:relative; }
li:before { content:""; position:absolute; left:2px; top:14px; width:6px; height:6px; border-radius:50%; background:var(--red); }
li .id { font-family:Menlo,monospace; font-size:12px; color:var(--sub); margin-right:8px; }
li .pg { color:var(--sub); font-size:12px; margin-left:6px; }
.tag { display:inline-block; font-size:11px; padding:1px 8px; border-radius:99px; margin-left:8px; }
.tag.single { background:#e8f0fe; color:#1a56db; }
.tag.multi { background:#fef3e2; color:#b45309; }
.tag.judge { background:#e7f6ec; color:#15803d; }
.foot { color:var(--sub); font-size:12px; line-height:1.7; }
details summary { cursor:pointer; font-size:13px; color:var(--sub); }
'''

parts = []
parts.append(f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>shard-01 抽检列表 · {len(UNITS)} 单元汇总</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header>
<h1>shard-01 · 抽检列表汇总</h1>
<div class="sub">中银研修课件知识点抽取与客观题生成 · 图像型 PDF（VLM 逐页判定）· 6 个单元全部完成并推送</div>
<div class="sub">抽样规则：确定性抽样（seed=unit_id），交叉复核双方使用同一份样本 · 抽检明细页在各单元分支 spotcheck/pages/&lt;uid&gt;.html</div>
<div class="rule"></div>
</header>
<div class="cards">
<div class="card"><div class="n">{len(UNITS)}</div><div class="t">完成单元</div></div>
<div class="card"><div class="n">{totals['pages']}</div><div class="t">PDF 总页数</div></div>
<div class="card"><div class="n">{totals['keep']}</div><div class="t">keep 页（准入）</div></div>
<div class="card"><div class="n">{totals['kb']}</div><div class="t">知识点</div></div>
<div class="card"><div class="n">{totals['q']}</div><div class="t">客观题（单选:多选:判断≈4:3:3）</div></div>
</div>
''')

for r in rows:
    audit_str = '、'.join(f'P{p}' for p in r['audit_pages'])
    parts.append(f'''
<div class="unit">
<h2><span class="uid">{r['uid']}</span>{esc(r['course'])}
<span class="meta">{esc(r['level'])} · 分支 {esc(r['branch'])} @ {esc(r['commit'])}</span></h2>
<div class="stats">
<div><b>{r['pages']}</b>PDF 页数</div>
<div><b class="red">{r['keep']}</b>keep 页（{r['rate']}%）</div>
<div><b>{r['reject']}</b>reject 页</div>
<div><b>{r['kb_total']}</b>知识点</div>
<div><b>{r['q_total']}</b>题目 {r['q_count'].get('single',0)}/{r['q_count'].get('multi',0)}/{r['q_count'].get('judge',0)}</div>
<div><b>{len(r['kb_sample'])}/{r['kb_total']}</b>抽检知识点</div>
<div><b>{len(r['question_ids'])}</b>抽检题目</div>
<div><b>{len(r['audit_pages'])}/{r['audit_total']}</b>拦截审计页</div>
</div>
<section>
<h3>知识点抽检样本（{len(r['kb_sample'])} 条）</h3>
<ul>''')
    for kid in r['kb_sample']:
        t, pg = r['titles'].get(kid, ('', []))
        parts.append(f'<li><span class="id">{esc(kid)}</span>{esc(t)}'
                     f'<span class="pg">（{"、".join(pg)}）</span></li>')
    parts.append(f'''</ul>
<h3>题目抽检样本（{len(r['question_ids'])} 题）</h3>
<ul>''')
    for q in r['qsamples']:
        ans = q['answer'] if isinstance(q['answer'], str) else '、'.join(q['answer'])
        parts.append(f'<li><span class="id">{esc(q["id"])}</span>'
                     f'<span class="tag {q["type"]}">{ {"single":"单选","multi":"多选","judge":"判断"}[q["type"]] }</span>'
                     f'{esc(q["stem"][:60])}{"…" if len(q["stem"])>60 else ""}'
                     f'<span class="pg">答案：{esc(ans)} · P{q["source_ref"]["pages"][0] if q["source_ref"]["pages"] else "?"}</span></li>')
    parts.append(f'''</ul>
<h3>页拦截审计样本（{len(r['audit_pages'])}/{r['audit_total']} 个 reject 页）</h3>
<ul><li>审计页：<span class="pg">{esc(audit_str)}（抽样覆盖 reject 页面，核对拦截理由与页图一致性）</span></li></ul>
<details><summary>来源 PDF</summary><div class="foot">{esc(r['pdf'])}</div></details>
</section>
</div>''')

parts.append('''
<div class="foot">
<p><b>shard-01 任务清单</b>：u-001（项目管理·初级）✅ · u-020（金融信息安全与合规·中级）✅ · u-034（科技安全合规及监管遵从·中级）✅ · u-038（ITIL服务管理·中级）✅ · u-054（变更管理与生产活动管理·中级）✅ · u-061（企业级业务架构进阶·高级）✅ · golden g-01 由基线覆盖 ✅</p>
<p>流程：pdfplumber 提取页图 → 2×2 网格（黄底页号水印）→ VLM 逐页判定与抽取（L0–L3 准入门槛）→ build_outputs.py 落盘 → validate.py 校验全绿 → sample_spotcheck.py 确定性抽样 → build_spotcheck_html.py 抽检页 → 分支提交推送。</p>
<p>抽检明细页位置：各单元分支 <code>spotcheck/pages/&lt;uid&gt;.html</code>（含抽中页大图）；本页为 shard-01 汇总视图。</p>
</div>
</div>
</body>
</html>''')

out = 'spotcheck/shard-01.html'
open(out, 'w', encoding='utf-8').write(''.join(parts))
print('生成', out, f'({os.path.getsize(out)//1024} KB)')
for r in rows:
    print(f"  {r['uid']} {r['level']} keep {r['keep']}/{r['pages']} ({r['rate']}%) kb {r['kb_total']} q {r['q_total']} @ {r['commit']}")
