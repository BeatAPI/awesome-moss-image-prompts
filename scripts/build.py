#!/usr/bin/env python3
"""Render the public image-and-prompt gallery from its canonical catalog."""
import base64
import hashlib
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
UTM = 'utm_source=github&utm_medium=referral&utm_campaign=awesome-moss-image-prompts'
GALLERY_EN = f'https://beatapi.io/moss-image-prompts?{UTM}'
GALLERY_ZH = f'https://beatapi.io/zh/moss-image-prompts?{UTM}'
PRICING_EN = f'https://beatapi.io/pricing?{UTM}'
PRICING_ZH = f'https://beatapi.io/zh/pricing?{UTM}'
DOCS_URL = 'https://beatapi.io/docs/quick-guide'

CATEGORIES = {
    'design': ('Posters & graphic design', '海报与平面设计', 'Design', '设计'),
    'product': ('Products & advertising', '产品与广告', 'Product', '产品'),
    'portrait': ('Portraits & fashion', '人像与时尚', 'Portrait', '人像'),
    'nature': ('Nature & animals', '自然与动物', 'Nature', '自然'),
    'architecture': ('Architecture & spaces', '建筑与空间', 'Architecture', '建筑'),
    'illustration': ('Illustration & anime', '插画与动漫', 'Illustration', '插画'),
    'creative': ('Creative & cinematic', '创意与电影感', 'Creative', '创意'),
}
SOURCE_DOMAINS = {
    'x': 'https://x.com/',
    'huggingface': 'https://huggingface.co/',
}
# Encoded blocklist to prevent accidental re-introduction of restricted domains.
_GUARD_B64 = [
    'Y2l2aXRhaQ==', 'cmVkZGl0LmNvbQ==', 'ZmFsLmFp', 'b3BlbnJvdXRlcg==',
    'cmVwbGljYXRl', 'a2llLmFp', 'd2F2ZXNwZWVk', 'YWltbGFwaQ==',
    'cGlhcGk=', 'bXVhcGk=', 'eW91bWluZA==', 'cHJvbXB0YmFzZQ==',
    'ZnJlZWJlYXRmaXQ=', 'ZXZhbGNhc2Vz',
]
_GUARD_TERMS = [base64.b64decode(item).decode('ascii') for item in _GUARD_B64]


def check_clean_text(text, label):
    low = text.lower()
    for term in _GUARD_TERMS:
        if term in low:
            raise ValueError(f'Disallowed source reference detected in {label}')


def validate(catalog):
    records = catalog['prompts']
    if len(records) < 50:
        raise ValueError('At least 50 verified examples are required')
    for field in ['id', 'slug', 'promptSha256']:
        if len({r[field] for r in records}) != len(records):
            raise ValueError('Duplicate ' + field)
    images = set()
    for r in records:
        check_clean_text(json.dumps(r, ensure_ascii=False), r['id'])
        normalized = re.sub(r'\s+', ' ', r['prompt']).lower()
        if len(r['prompt'].strip()) < 20 or hashlib.sha256(normalized.encode()).hexdigest() != r['promptSha256']:
            raise ValueError('Missing complete prompt or invalid digest: ' + r['id'])
        if r['image']['originalSha256'] in images:
            raise ValueError('Duplicate source image')
        images.add(r['image']['originalSha256'])
        source = r['source']
        if not source['author'] or not source['url'].startswith(SOURCE_DOMAINS.get(source['platform'], '\0')):
            raise ValueError('Missing or disallowed source: ' + r['id'])
        if r['category'] not in CATEGORIES or min(r['image']['width'], r['image']['height']) <= 0:
            raise ValueError('Invalid category or dimensions: ' + r['id'])
        if r['rights']['commercialReuse'] != 'not-confirmed':
            raise ValueError('Creator permission must not be inferred')
    return records


def code_block(text, kind='text'):
    fence = '~' * max(4, max((len(x) for x in re.findall(r'~+', text)), default=0) + 1)
    return f'{fence}{kind}\n{text}\n{fence}'


def truncate_title(title, limit=56):
    clean = re.sub(r'\s+', ' ', title).strip()
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1]
    if ' ' in cut and len(cut.rsplit(' ', 1)[0]) >= 24:
        cut = cut.rsplit(' ', 1)[0]
    return cut.rstrip(' ,.;:-—') + '…'


def card_cell(r, zh=False):
    title_full = html.escape(r['title'])
    title_short = html.escape(truncate_title(r['title']))
    detail_href = f'./prompts/{r["slug"]}.md'
    source_url = html.escape(r['source'].get('promptUrl') or r['source']['url'])
    author = html.escape(r['source']['author'].lstrip('@'))
    img_thumb = html.escape(r['image']['thumbnail'])
    img_full = html.escape(r['image']['url'])
    _, _, cat_short_en, cat_short_zh = CATEGORIES[r['category']]
    cat_short = cat_short_zh if zh else cat_short_en
    gallery_url = GALLERY_ZH if zh else GALLERY_EN
    prompt_lbl = '提示词' if zh else 'Prompt'
    full_lbl = '原图' if zh else 'Full Image'
    web_lbl = '在线画廊' if zh else 'Web Gallery'
    return (
        '    <td width="33%" valign="top">\n'
        f'      <a href="{detail_href}"><img src="{img_thumb}" alt="{title_full}" width="100%" /></a><br />\n'
        f'      <b><a href="{detail_href}">{title_short}</a></b><br />\n'
        f'      <a href="{source_url}">@{author}</a> · <a href="{detail_href}">{prompt_lbl}</a> · <a href="{img_full}">{full_lbl}</a><br />\n'
        f'      <sub>{html.escape(cat_short)} · <a href="{gallery_url}">{web_lbl}</a></sub>\n'
        '    </td>'
    )


def render_grid(records, zh=False):
    rows = ['<table>']
    for i in range(0, len(records), 3):
        chunk = records[i:i + 3]
        rows.append('  <tr>')
        for r in chunk:
            rows.append(card_cell(r, zh=zh))
        for _ in range(3 - len(chunk)):
            rows.append('    <td width="33%" valign="top"></td>')
        rows.append('  </tr>')
    rows.append('</table>')
    return '\n'.join(rows)


def example(r, number=None, zh=False):
    title = html.escape(r['title'])
    heading = f'{number}. {title}' if number else title
    summary = html.escape(re.sub(r'\s+', ' ', r['prompt'])[:150].strip()) + '…'
    label = '完整提示词' if zh else 'Prompt'
    source = r['source'].get('promptUrl') or r['source']['url']
    author = r['source']['author'].lstrip('@')
    kind = 'json' if r['promptFormat'] == 'layout' else 'text'
    gallery_url = GALLERY_ZH if zh else GALLERY_EN
    return '\n\n'.join([
        f'### {heading}',
        f'<a href="{r["image"]["url"]}">\n  <img src="{r["image"]["thumbnail"]}" alt="{title}" width="700" />\n</a>',
        f'<details>\n<summary><strong>{label}</strong> — {summary}</summary>\n\n{code_block(r["prompt"], kind)}\n\n</details>',
        f'**[@{author}]({source})** · [Prompt Detail](../{r["slug"]}.md) · [Web Gallery]({gallery_url}) · {r["image"]["width"]} × {r["image"]["height"]}',
        '---',
    ])


def build(catalog):
    records = validate(catalog)
    outputs = {Path('prompts/catalog.json'): json.dumps(catalog, ensure_ascii=False, indent=2)}
    for r in records:
        source = r['source'].get('promptUrl') or r['source']['url']
        author = r['source']['author'].lstrip('@')
        parts = [
            f'# {r["title"]}',
            f'[Web Gallery]({GALLERY_EN}) · [@{author}]({source}) · [All Prompts](./README.md)',
            f'![{html.escape(r["title"])}]({r["image"]["url"]})',
            '## Prompt',
            code_block(r['prompt'], 'json' if r['promptFormat'] == 'layout' else 'text'),
        ]
        if r['negativePrompt']:
            parts += ['## Negative prompt', code_block(r['negativePrompt'])]
        settings = {'model': 'MOSS-Image', 'width': r['image']['width'], 'height': r['image']['height'], **r['settings']}
        if r['variant'] != 'Unknown':
            settings['variant'] = r['variant']
        parts += ['## Settings', code_block(json.dumps(settings, ensure_ascii=False, indent=2), 'json')]
        if r['loras']:
            parts += ['LoRA: ' + ', '.join('`' + name + '`' for name in r['loras'])]
        outputs[Path('prompts') / (r['slug'] + '.md')] = '\n\n'.join(parts)

    active_categories = []
    rows_en, rows_zh = [], []
    cat_pills_en, cat_pills_zh = [], []
    ordered_records = []
    for category, (label_en, label_zh, short_en, short_zh) in CATEGORIES.items():
        selected = [r for r in records if r['category'] == category]
        if not selected:
            continue
        active_categories.append((category, label_en, label_zh, selected))
        ordered_records.extend(selected)
        rows_en.append(f'| [{label_en}](./categories/{category}.md) | {len(selected)} |')
        rows_zh.append(f'| [{label_zh}](./categories/{category}.md) | {len(selected)} |')
        cat_pills_en.append(f'[{short_en} ({len(selected)})](./prompts/categories/{category}.md)')
        cat_pills_zh.append(f'[{short_zh} ({len(selected)})](./prompts/categories/{category}.md)')
        body = [
            f'# {label_en}',
            f'[All {len(records)} prompts](../README.md) · [Home](../../README.md) · [Live Prompt Gallery]({GALLERY_EN})',
        ]
        body.extend(example(r, i) for i, r in enumerate(selected, 1))
        outputs[Path('prompts/categories') / (category + '.md')] = '\n\n'.join(body)

    count = len(ordered_records)
    for zh in [False, True]:
        gallery_url = GALLERY_ZH if zh else GALLERY_EN
        pricing_url = PRICING_ZH if zh else PRICING_EN
        hero_alt = 'MOSS-Image 提示词画廊 — BeatAPI' if zh else 'MOSS-Image Prompt Gallery by BeatAPI'
        hero = (
            '<p align="center">\n'
            f'  <a href="{gallery_url}">\n'
            f'    <img src="./assets/readme-hero.png" alt="{hero_alt}" width="100%" />\n'
            '  </a>\n'
            '</p>'
        )
        nav = (
            f'**[在线提示词画廊]({gallery_url})** · '
            f'**[价格方案]({pricing_url})** · '
            f'**[API 文档]({DOCS_URL})** · '
            f'**[English](./README.md)** · '
            f'**[全部 {count} 条提示词](./prompts/README.md)**'
            if zh else
            f'**[Live Prompt Gallery]({gallery_url})** · '
            f'**[Pricing]({pricing_url})** · '
            f'**[API Docs]({DOCS_URL})** · '
            f'**[中文](./README.zh-CN.md)** · '
            f'**[All {count} Prompts](./prompts/README.md)**'
        )
        intro = (
            f'精选 **{count} 组来自 X 创作者的 MOSS-Image 真实图片与完整提示词**，涵盖海报设计、人像时尚、自然摄影、建筑空间、插画与电影感场景。由 [BeatAPI]({gallery_url}) 整理。'
            if zh else
            f'**{count} verified X-sourced MOSS-Image examples with full images, complete prompts, and generation settings.** Curated by [BeatAPI]({gallery_url}).'
        )
        cat_bar = (
            '**分类浏览：** ' + ' · '.join(cat_pills_zh)
            if zh else
            '**Categories:** ' + ' · '.join(cat_pills_en)
        )
        parts = [
            hero,
            '# Awesome MOSS-Image Prompts',
            intro,
            nav,
            cat_bar,
            f'## 全部 {count} 组视觉画廊' if zh else f'## All {count} MOSS-Image Prompt Examples',
            render_grid(ordered_records, zh=zh),
            f'**[按分类表浏览全部 {count} 条提示词 →](./prompts/README.md)**'
            if zh else
            f'**[Browse all {count} prompts in index table →](./prompts/README.md)**',
            '## 更多 BeatAPI 案例库' if zh else '## More from BeatAPI',
            f'[MiniMax H3](https://github.com/BeatAPI/awesome-minimax-h3-prompts) · [Seedance 2.5](https://github.com/BeatAPI/awesome-seedance-2-5-prompts) · [全部画廊](https://beatapi.io/gallery)'
            if zh else
            '[MiniMax H3](https://github.com/BeatAPI/awesome-minimax-h3-prompts) · [Seedance 2.5](https://github.com/BeatAPI/awesome-seedance-2-5-prompts) · [All galleries](https://beatapi.io/gallery)',
            '[贡献指南](./CONTRIBUTING.md) · [许可协议](./LICENSE.md) · [JSON 数据目录](./prompts/catalog.json)'
            if zh else
            '[Contributing](./CONTRIBUTING.md) · [License](./LICENSE.md) · [JSON catalog](./prompts/catalog.json)',
        ]
        outputs[Path('README.zh-CN.md' if zh else 'README.md')] = '\n\n'.join(parts)

    index = [
        f'# All {count} MOSS-Image prompts',
        f'[Live Prompt Gallery]({GALLERY_EN}) · [Visual Grid](../README.md) · [Pricing]({PRICING_EN}) · [API Docs]({DOCS_URL})',
        '| Collection | Examples |\n| --- | ---: |\n' + '\n'.join(rows_en),
    ]
    for category, label_en, _, selected in active_categories:
        table = ['| Image & complete prompt | Creator | Format |', '| --- | --- | --- |']
        for r in selected:
            author = r['source']['author'].lstrip('@')
            src = r['source'].get('promptUrl') or r['source']['url']
            fmt = 'JSON' if r['promptFormat'] == 'layout' else 'Text'
            table.append(f'| [{r["title"].replace("|", "—")}](./{r["slug"]}.md) | [@{author}]({src}) | {fmt} |')
        index += [f'## {label_en}', '\n'.join(table)]
    outputs[Path('prompts/README.md')] = '\n\n'.join(index)

    rendered = {p: '\n'.join(line.rstrip() for line in text.splitlines()).rstrip() + '\n' for p, text in outputs.items()}
    for p, text in rendered.items():
        check_clean_text(text, str(p))
    return rendered


def find_orphans(expected_paths):
    expected_prompts = {p for p in expected_paths if p.parent == Path('prompts') and p.suffix == '.md'}
    expected_cats = {p for p in expected_paths if p.parent == Path('prompts/categories') and p.suffix == '.md'}
    orphans = []
    prompts_dir = ROOT / 'prompts'
    if prompts_dir.exists():
        for f in prompts_dir.glob('*.md'):
            rel = f.relative_to(ROOT)
            if rel not in expected_prompts:
                orphans.append(rel)
    cats_dir = ROOT / 'prompts/categories'
    if cats_dir.exists():
        for f in cats_dir.glob('*.md'):
            rel = f.relative_to(ROOT)
            if rel not in expected_cats:
                orphans.append(rel)
    return sorted(orphans)


if __name__ == '__main__':
    catalog = json.loads((ROOT / 'sources/verified.json').read_text())
    outputs = build(catalog)
    orphans = find_orphans(set(outputs.keys()))
    if '--check' in sys.argv:
        if orphans:
            raise SystemExit('Orphan generated files found: ' + ', '.join(str(p) for p in orphans[:10]))
        for path, text in outputs.items():
            dest = ROOT / path
            if not dest.exists() or dest.read_text() != text:
                raise SystemExit('Stale generated file: ' + str(path))
    else:
        for rel in orphans:
            (ROOT / rel).unlink()
        for path, text in outputs.items():
            dest = ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
    print(json.dumps({'examples': len(catalog['prompts']), 'generatedFiles': len(outputs), 'check': 'passed'}))
