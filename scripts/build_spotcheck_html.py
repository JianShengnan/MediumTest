#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成单元人工抽检页：spotcheck/pages/<unit>.html

布局：左侧大图区（仅渲染样本涉及的页，带页锚点），右侧抽检条目卡片
（知识点卡内嵌其题目卡 + 页拦截审计卡）。每条目提供 通过/不通过/存疑
按钮与备注框；导出按钮生成结果 JSON（提交到 spotcheck/results/）。
"""
import json, os, re, argparse, shutil, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
e = html.escape


def render_page_image(unit_id, pages, pdf):
    """确保所需页图存在，返回 页码->相对图片路径"""
    img_dir = f'{ROOT}/spotcheck/pages_img/{unit_id}'
    os.makedirs(img_dir, exist_ok=True)
    mapping = {}
    missing = []
    for p in pages:
        fn = f'{img_dir}/p{p:03d}.jpg'
        if not os.path.exists(fn):
            missing.append(p)
        mapping[p] = f'../pages_img/{unit_id}/p{p:03d}.jpg'
    if missing:
        import pdfplumber, logging
        logging.disable(logging.CRITICAL)
        with pdfplumber.open(f'{ROOT}/{pdf}') as pdf:
            for p in missing:
                fn = f'{img_dir}/p{p:03d}.jpg'
                pg = pdf.pages[p - 1]
                if pg.images:
                    d = pg.images[0]['stream'].get_data()
                    ext = 'jpg' if d[:2] == b'\xff\xd8' else 'png'
                    if ext != 'jpg':
                        from PIL import Image
                        import io
                        Image.open(io.BytesIO(d)).convert('RGB').save(fn, 'JPEG', quality=88)
                    else:
                        open(fn, 'wb').write(d)
    return mapping


def build(unit_id):
    sample = json.load(open(f'{ROOT}/spotcheck/samples/{unit_id}.json', encoding='utf-8'))
    questions = {}
    qfile = glob.glob(f'{ROOT}/questions/*/{unit_id}.jsonl')
    if qfile:
        for line in open(qfile[0], encoding='utf-8'):
            q = json.loads(line)
            questions[q['id']] = q
    pdf = sample.get('source_pdf')
    all_pages = sorted({p for k in sample['kb_detail'] for p in k['pages']} | set(sample['audit_pages']))
    imgs = render_page_image(unit_id, all_pages, pdf) if pdf else {}

    # 页图片大图区
    img_html = '\n'.join(
        f'<div class="pgwrap" id="pg-{p}"><div class="pglabel">P{p}</div>'
        f'<img loading="lazy" src="{imgs[p]}" alt="P{p}"></div>'
        for p in all_pages)

    TYPENAME = {'single': '单选', 'multi': '多选', 'judge': '判断'}
    def q_card(q):
        ans = '、'.join(q['answer']) if isinstance(q['answer'], list) else q['answer']
        opts = ''
        if q['type'] in ('single', 'multi'):
            aset = set(q['answer']) if isinstance(q['answer'], list) else {q['answer']}
            for o in q['options']:
                letter = o.split('.')[0].strip()
                opts += f'<div class="opt{" opt-c" if letter in aset else ""}">{e(o)}{" ✅" if letter in aset else ""}</div>'
        return f'''<div class="qcard sub-item" data-id="{e(q['id'])}">
<div class="it-head"><span class="iid">{e(q['id'])}</span><span class="tag">{TYPENAME[q['type']]}</span>
<span class="it-src">溯源：{e(q['source_kb_id'])} · P{q['source_ref']['pages'][0]}</span></div>
<div class="stem">{e(q['stem'])}</div>{opts}
<div class="ansl">答案：<b>{e(ans)}</b>　解析：{e(q['explanation'])}</div>
{verdict_buttons()}</div>'''

    def verdict_buttons():
        return '''<div class="verdict">
<button class="vb pass" onclick="setV(this,'pass')">✓ 通过</button>
<button class="vb fail" onclick="setV(this,'fail')">✗ 不通过</button>
<button class="vb unc" onclick="setV(this,'uncertain')">? 存疑</button>
<input class="comment" placeholder="备注（不通过/存疑必填原因）">
</div>'''

    kb_cards = []
    for k in sample['kb_detail']:
        qs = [questions[qid] for qid in sample['question_ids'] if questions.get(qid, {}).get('source_kb_id') == k['kb_id']]
        pts = ''.join(f'<li>{e(p)}</li>' for p in k['points'])
        pglinks = ' '.join(f'<a class="plink" onclick="gotoPg({p})" href="javascript:void(0)">P{p}↗</a>' for p in k['pages'])
        kb_cards.append(f'''<div class="kcard item" data-id="{e(k['kb_id'])}">
<div class="it-head"><span class="iid">{e(k['kb_id'])}</span><b>{e(k['title'])}</b>
<span class="it-src">来源页 {pglinks}</span></div>
<div class="kb-def">{e(k['definition'])}</div>
<ul class="kb-pts">{pts}</ul>
{''.join(q_card(q) for q in qs)}
{verdict_buttons()}</div>''')

    audit_cards = '\n'.join(f'''<div class="acard item" data-id="page-{p}">
<div class="it-head"><span class="iid">page-{p}</span><span class="tag">拦截审计</span>
<span class="it-src">来源页 <a class="plink" onclick="gotoPg({p})" href="javascript:void(0)">P{p}↗</a></span></div>
<div class="kb-def">该页在 L1 判定中被拦截（不抽取）。请对照左侧原页确认：<b>通过 = 拦截正确（确实无可考理论内容）；不通过 = 存在漏抽的理论内容（备注中写明）。</b></div>
{verdict_buttons()}</div>''' for p in sample['audit_pages'])

    html_doc = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(unit_id)} 人工抽检</title>
<style>
*{{box-sizing:border-box}} body{{margin:0;font-family:"PingFang SC","Microsoft YaHei",sans-serif;background:#f4f6f8;color:#222}}
header{{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid #e0e3e8;padding:10px 18px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}}
header h1{{font-size:16px;margin:0}}
.pill{{background:#eef2f7;border-radius:12px;padding:3px 12px;font-size:12px;color:#555}}
.namebox{{margin-left:auto;display:flex;gap:8px;align-items:center;font-size:13px}}
.namebox input{{border:1px solid #c8cdd6;border-radius:6px;padding:5px 9px;width:120px}}
.btn{{border:0;border-radius:7px;padding:7px 16px;cursor:pointer;font-size:13px;font-weight:600}}
.btn-export{{background:#1a5fb4;color:#fff}} .btn-copy{{background:#eef2f7;color:#333}}
.layout{{display:flex;gap:0;align-items:flex-start}}
.viewer{{flex:0 0 55%;max-width:55%;padding:14px 18px;overflow:visible}}
.pgwrap{{margin-bottom:18px}} .pgwrap img{{width:100%;border:1px solid #d6dade;border-radius:8px;display:block;box-shadow:0 1px 4px rgba(0,0,0,.08)}}
.pglabel{{font-weight:700;color:#1a5fb4;margin-bottom:4px;font-size:14px}}
.items{{flex:1;padding:14px 18px;min-width:0}}
.item,.sub-item{{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:12px 14px;margin-bottom:12px}}
.sub-item{{background:#fafcfd;margin:10px 0 4px;border-left:3px solid #cdd8e6}}
.it-head{{display:flex;gap:8px;align-items:center;margin-bottom:6px;flex-wrap:wrap}}
.iid{{font-family:monospace;font-weight:700;color:#1a5fb4;font-size:13px}}
.tag{{background:#eef2f7;color:#555;border-radius:10px;padding:1px 9px;font-size:12px}}
.it-src{{color:#999;font-size:12px;margin-left:auto}}
.plink{{color:#1a5fb4;cursor:pointer;text-decoration:underline}}
.kb-def{{font-size:13px;margin:4px 0}} .kb-pts{{font-size:13px;padding-left:18px;margin:4px 0;line-height:1.6}}
.stem{{font-size:14px;margin:4px 0}} .opt{{font-size:13px;padding:3px 8px;margin:2px 0;border-radius:5px}}
.opt-c{{background:#e8f7ee;color:#1a7f4b;font-weight:600}}
.ansl{{font-size:12px;color:#555;margin-top:4px;line-height:1.5}}
.verdict{{display:flex;gap:8px;margin-top:8px;align-items:center;flex-wrap:wrap}}
.vb{{border:1.5px solid #c8cdd6;background:#fff;border-radius:7px;padding:5px 14px;cursor:pointer;font-size:13px;font-weight:600;color:#666}}
.vb.sel-pass{{background:#1a7f4b;color:#fff;border-color:#1a7f4b}}
.vb.sel-fail{{background:#b3261e;color:#fff;border-color:#b3261e}}
.vb.sel-uncertain{{background:#b8860b;color:#fff;border-color:#b8860b}}
.comment{{flex:1;min-width:160px;border:1px solid #c8cdd6;border-radius:6px;padding:5px 9px;font-size:12px}}
.progress{{position:sticky;top:52px;z-index:19;background:#eef2f7;padding:6px 18px;font-size:13px}}
.item-done .it-head{{}} .ok-count{{color:#1a7f4b;font-weight:700}}
.acard{{border-left:3px solid #b8860b}}
footer{{padding:10px 18px;color:#888;font-size:12px}}
#exportArea{{width:100%;height:110px;font-family:monospace;font-size:11px;margin-top:8px}}
</style></head><body>
<header><h1>{e(unit_id)} 人工抽检</h1>
<span class="pill">样本：知识点 {len(sample['kb_detail'])}/{sample['kb_total']} · 题目 {len(sample['question_ids'])} · 拦截审计 {len(sample['audit_pages'])} 页</span>
<span class="pill">规范 {e(sample['spec_version'])}</span>
<div class="namebox">复核人 <input id="reviewer" placeholder="姓名（导出前必填）">
<button class="btn btn-export" onclick="exportJson()">导出结果 JSON</button>
<button class="btn btn-copy" onclick="copyJson()">复制到剪贴板</button></div></header>
<div class="progress" id="progress">抽检进度：<span class="ok-count" id="pcount">0 / {len(sample['kb_detail']) + len(sample['audit_pages'])}</span>（知识点+拦截页已判定；题目随所属知识点一并判定，亦可单独改判）</div>
<div class="layout">
<div class="viewer">{img_html}</div>
<div class="items">
{''.join(kb_cards)}
<h3 style="margin:16px 0 8px;color:#9a6b00">页拦截审计（确认 L1 是否漏抽）</h3>
{audit_cards}
<textarea id="exportArea" placeholder="点击「导出结果 JSON」后，此处生成结果；下载文件或复制内容提交到 spotcheck/results/"></textarea>
</div></div>
<footer>判定口径：知识点 = 定义/要点与原页一致、无编造（对照左图）；题目 = 答案唯一可判、解析与证据一致；审计页 = 拦截正确。导出文件名建议：spotcheck-{e(unit_id)}-<复核人>-r1.json</footer>
<script>
const verdicts = {{}};
function setV(btn, v) {{
  const card = btn.closest('[data-id]');
  const id = card.dataset.id;
  card.querySelectorAll('.vb').forEach(b => b.className = 'vb ' + (b === btn ? 'sel-' + v : ''));
  verdicts[id] = {{verdict: v, comment: card.querySelector('.comment').value}};
  updateProgress();
}}
document.addEventListener('input', ev => {{
  if (ev.target.classList.contains('comment')) {{
    const card = ev.target.closest('[data-id]');
    if (verdicts[card.dataset.id]) verdicts[card.dataset.id].comment = ev.target.value;
  }}
}});
function updateProgress() {{
  const done = Object.keys(verdicts).length;
  document.getElementById('pcount').textContent = done + ' / ' + ({len(sample['kb_detail']) + len(sample['audit_pages'])});
}}
function gotoPg(p) {{
  document.getElementById('pg-' + p).scrollIntoView({{behavior: 'smooth'}});
  const el = document.getElementById('pg-' + p).querySelector('img');
  el.style.outline = '3px solid #1a5fb4'; setTimeout(() => el.style.outline = '', 1600);
}}
function collect() {{
  const reviewer = document.getElementById('reviewer').value.trim();
  if (!reviewer) {{ alert('请先填写复核人姓名'); return null; }}
  for (const [id, v] of Object.entries(verdicts)) {{
    if (v.verdict !== 'pass' && !v.comment.trim()) {{ alert('条目 ' + id + ' 为不通过/存疑，必须填写原因'); return null; }}
  }}
  return {{
    unit_id: '{unit_id}', spec_version: '{sample['spec_version']}', reviewer: reviewer,
    round: 1, mode: 'spotcheck', exported_at: new Date().toISOString(),
    summary: {{items_total: {len(sample['kb_detail']) + len(sample['audit_pages'])},
              items_judged: Object.keys(verdicts).length,
              pass: Object.values(verdicts).filter(v => v.verdict === 'pass').length,
              fail: Object.values(verdicts).filter(v => v.verdict === 'fail').length,
              uncertain: Object.values(verdicts).filter(v => v.verdict === 'uncertain').length}},
    verdicts: verdicts
  }};
}}
function exportJson() {{
  const data = collect(); if (!data) return;
  const txt = JSON.stringify(data, null, 1);
  document.getElementById('exportArea').value = txt;
  const blob = new Blob([txt], {{type: 'application/json'}});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'spotcheck-{unit_id}-' + document.getElementById('reviewer').value.trim() + '-r1.json';
  a.click();
}}
function copyJson() {{
  const data = collect(); if (!data) return;
  document.getElementById('exportArea').value = JSON.stringify(data, null, 1);
  navigator.clipboard.writeText(JSON.stringify(data)).then(() => alert('已复制，可粘贴提交到 spotcheck/results/'));
}}
</script></body></html>'''

    out = f'{ROOT}/spotcheck/pages/{unit_id}.html'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html_doc)
    print(f'抽检页: spotcheck/pages/{unit_id}.html  ({os.path.getsize(out)/1024:.0f} KB)')
    print(f'大图页: {len(all_pages)} 张 -> spotcheck/pages_img/{unit_id}/')


import glob
if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit', required=True)
    a = ap.parse_args()
    build(a.unit)
