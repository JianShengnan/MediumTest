#!/usr/bin/env python3
"""为单个 unit 生成页图与 2×2 带页码水印网格图（供 VLM 抽取）。

用法: python3 scripts/make_grids.py <unit_id> <pdf相对路径>
产出: work/<unit_id>/pages/pNNN.jpg、work/<unit_id>/grids/gridNN.jpg、work/<unit_id>/pages.json
"""
import sys, os, io, json, hashlib, logging
logging.disable(logging.CRITICAL)
import pdfplumber
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

unit_id, pdf_path = sys.argv[1], sys.argv[2]
work = f'work/{unit_id}'
os.makedirs(f'{work}/pages', exist_ok=True)
os.makedirs(f'{work}/grids', exist_ok=True)

def decode_page(p):
    """解码页面内嵌图像 → PIL Image（含 md5 去重所需原始字节）。"""
    img = p.images[0]
    stream = img['stream']
    raw = stream.get_data()
    md5 = hashlib.md5(raw).hexdigest()
    attrs = stream.attrs
    filt = str(attrs.get('Filter', ''))
    if 'DCT' in filt:
        return Image.open(io.BytesIO(raw)).convert('RGB'), md5
    # FlateDecode 裸像素重建
    w, h = int(img['srcsize'][0]), int(img['srcsize'][1])
    try:
        cs = str(attrs.get('ColorSpace', ''))
        mode = 'L' if 'Gray' in cs else 'RGB'
        expected = w * h * (1 if mode == 'L' else 3)
        if len(raw) < expected:
            raw = raw.ljust(expected, b'\xff')
        return Image.frombytes(mode, (w, h), raw[:expected]).convert('RGB'), md5
    except Exception:
        # 兜底：栅格化整页
        pi = p.to_image(resolution=100)
        return pi.original.convert('RGB'), md5

meta = []
seen = {}
with pdfplumber.open(pdf_path) as pdf:
    n = len(pdf.pages)
    for i, p in enumerate(pdf.pages, 1):
        out = f'{work}/pages/p{i:03d}.jpg'
        if not p.images:
            pi = p.to_image(resolution=100)
            im = pi.original.convert('RGB')
            buf = io.BytesIO(); im.save(buf, 'JPEG', quality=80)
            raw = buf.getvalue(); md5 = hashlib.md5(raw).hexdigest()
            im.save(out, 'JPEG', quality=80)
        else:
            im, md5 = decode_page(p)
            if md5 in seen:
                im = Image.open(f"{work}/pages/p{seen[md5]:03d}.jpg")
            im.save(out, 'JPEG', quality=80)
            if md5 not in seen:
                seen[md5] = i
        meta.append({'page': i, 'img': f'p{i:03d}.jpg', 'bytes': os.path.getsize(out),
                     'md5': md5, 'dup_of': seen.get(md5) if seen.get(md5) != i else None})

# 2×2 网格，每格宽 760px，格间留白，左上角黄底黑字 P<n> 水印
CELL_W = 960
PAD = 8
grids = []
cells_per_grid = 4
for gi, start in enumerate(range(0, n, cells_per_grid), 1):
    group = meta[start:start + cells_per_grid]
    ims = []
    for m in group:
        im = Image.open(f"{work}/pages/{m['img']}")
        if im.width != CELL_W:
            ratio = CELL_W / im.width
            im = im.resize((CELL_W, max(1, int(im.height * ratio))))
        d = ImageDraw.Draw(im)
        tw, th = 64, 30
        d.rectangle([2, 2, 2 + tw, 2 + th], fill=(255, 210, 0))
        d.text((10, 8), f"P{m['page']}", fill=(0, 0, 0))
        ims.append(im)
    row_h = [max((ims[r * 2 + j].height for j in (0, 1) if r * 2 + j < len(ims)), default=0) for r in range(2)]
    W = CELL_W * 2 + PAD * 3
    H = sum(row_h) + PAD * 3
    grid = Image.new('RGB', (W, H), (40, 40, 40))
    for idx, im in enumerate(ims):
        r, c = divmod(idx, 2)
        x = PAD + c * (CELL_W + PAD)
        y = PAD + sum(row_h[:r]) + r * PAD
        grid.paste(im, (x, y))
    gp = f'{work}/grids/grid{gi:02d}.jpg'
    grid.save(gp, 'JPEG', quality=80)
    grids.append({'grid': f'grid{gi:02d}.jpg', 'pages': [m['page'] for m in group]})

with open(f'{work}/pages.json', 'w', encoding='utf-8') as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)

dups = [m for m in meta if m['dup_of']]
print(f'{unit_id}: {n} 页 → {len(grids)} 个网格；去重页 {len(dups)}')
if dups:
    print('  重复页:', ', '.join(f"P{m['page']}=P{m['dup_of']}" for m in dups))
print('网格页序:', ' | '.join(f"grid{g['grid'][4:6]}: {g['pages']}" for g in grids))
