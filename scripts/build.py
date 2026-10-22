#!/usr/bin/env python3
"""Render the public image-and-prompt gallery from its canonical catalog."""
import hashlib
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = {
    'design': ('Posters & graphic design', '海报与平面设计'),
    'product': ('Products & advertising', '产品与广告'),
    'portrait': ('Portraits & fashion', '人像与时尚'),
    'nature': ('Nature & animals', '自然与动物'),
    'architecture': ('Architecture & spaces', '建筑与空间'),
    'illustration': ('Illustration & anime', '插画与动漫'),
    'creative': ('Creative & cinematic', '创意与电影感'),
}
SOURCE_DOMAINS = {'x': 'https://x.com/', 'reddit': 'https://www.reddit.com/',
                  'civitai': 'https://civitai.com/', 'huggingface': 'https://huggingface.co/'}

README_FEATURED = {'design': ['moss-fad9ef7101db', 'moss-d8d2d50196bd', 'moss-ead70cf69a80', 'moss-a21032e55e9a', 'moss-1ad5a2d4ee52'], 'product': ['moss-77d60f1c9773', 'moss-1e32a6adc5d2', 'moss-a58f35539e19', 'moss-275359143515', 'moss-19fd1df0833e'], 'portrait': ['moss-0225503e282c', 'moss-23553505badb', 'moss-e00466dadae7', 'moss-d76b66feebef', 'moss-265988dd5f57'], 'nature': ['moss-00592fefbfc4', 'moss-09921e4e3c8e', 'moss-101cc6989756', 'moss-e0b0f50a1636', 'moss-f4e2062f2c78'], 'architecture': ['moss-68d51c0ec3d9', 'moss-250a209b604b', 'moss-e9449fce58ba', 'moss-0f3481b4bc23', 'moss-002439115e1c'], 'illustration': ['moss-242f8a8f124f', 'moss-be1e9735a8ef', 'moss-b1a9d70df03c', 'moss-45a7ab0f7bdd', 'moss-95dc480e7402'], 'creative': ['moss-03a3a81d7674', 'moss-706122fb086b', 'moss-f15ca2995c7a', 'moss-b0bf1aa6c934', 'moss-34a7652974b7']}


def validate(catalog):
    records = catalog['prompts']
    if len(records) < 500:
        raise ValueError('At least 500 complete examples are required')
    for field in ['id', 'slug', 'promptSha256']:
        if len({r[field] for r in records}) != len(records):
            raise ValueError('Duplicate ' + field)
    images = set()
    for r in records:
        normalized = re.sub(r'\s+', ' ', r['prompt']).lower()
        if len(r['prompt'].strip()) < 20 or hashlib.sha256(normalized.encode()).hexdigest() != r['promptSha256']:
            raise ValueError('Missing complete prompt or invalid digest: ' + r['id'])
        if r['image']['originalSha256'] in images:
            raise ValueError('Duplicate source image')
        images.add(r['image']['originalSha256'])
        source = r['source']
        if not source['author'] or not source['url'].startswith(SOURCE_DOMAINS.get(source['platform'], '\0')):
            raise ValueError('Missing source: ' + r['id'])
        if r['category'] not in CATEGORIES or min(r['image']['width'], r['image']['height']) <= 0:
            raise ValueError('Invalid category or dimensions: ' + r['id'])
        if r['rights']['commercialReuse'] != 'not-confirmed':
            raise ValueError('Creator permission must not be inferred')
    return records


def code_block(text, kind='text'):
    fence = '~' * max(4, max((len(x) for x in re.findall(r'~+', text)), default=0) + 1)
    return f'{fence}{kind}\n{text}\n{fence}'


def example(r, number=None, zh=False):
    title = html.escape(r['title'])
    heading = f'{number}. {title}' if number else title
    summary = html.escape(re.sub(r'\s+', ' ', r['prompt'])[:150].strip()) + '…'
    label = '完整提示词' if zh else 'Prompt'
    source = r['source'].get('promptUrl') or r['source']['url']
    kind = 'json' if r['promptFormat'] == 'layout' else 'text'
    return '\n\n'.join([
        f'### {heading}',
        f'<a href="{r["image"]["url"]}">\n  <img src="{r["image"]["thumbnail"]}" alt="{title}" width="700" />\n</a>',
        f'<details>\n<summary><strong>{label}</strong> — {summary}</summary>\n\n{code_block(r["prompt"], kind)}\n\n</details>',
        f'**[Source]({source})** · [Gallery](https://beatapi.io/prompts/moss-image/{r["slug"]}) · {r["image"]["width"]} × {r["image"]["height"]}',
        '---',
    ])


def build(catalog):
    records = validate(catalog)
    outputs = {Path('prompts/catalog.json'): json.dumps(catalog, ensure_ascii=False, indent=2)}
    for r in records:
        source = r['source'].get('promptUrl') or r['source']['url']
        parts = [f'# {r["title"]}', f'[Gallery](https://beatapi.io/prompts/moss-image/{r["slug"]}) · [Source]({source})',
                 f'![{html.escape(r["title"])}]({r["image"]["url"]})', '## Prompt',
                 code_block(r['prompt'], 'json' if r['promptFormat'] == 'layout' else 'text')]
        if r['negativePrompt']:
            parts += ['## Negative prompt', code_block(r['negativePrompt'])]
        settings = {'model': 'MOSS-Image', 'width': r['image']['width'], 'height': r['image']['height'], **r['settings']}
        if r['variant'] != 'Unknown':
            settings['variant'] = r['variant']
        parts += ['## Settings', code_block(json.dumps(settings, ensure_ascii=False, indent=2), 'json')]
        if r['loras']:
            parts += ['LoRA: ' + ', '.join('`' + name + '`' for name in r['loras'])]
        outputs[Path('prompts') / (r['slug'] + '.md')] = '\n\n'.join(parts)

    rows, rows_zh = [], []
    for category, (label, label_zh) in CATEGORIES.items():
        selected = [r for r in records if r['category'] == category]
        rows.append(f'| [{label}](prompts/categories/{category}.md) | {len(selected)} |')
        rows_zh.append(f'| [{label_zh}](prompts/categories/{category}.md) | {len(selected)} |')
        body = [f'# {label}', '[All prompts](../README.md) · [Website](https://beatapi.io/moss-image-prompts)']
        body.extend(example(r, i) for i, r in enumerate(selected, 1))
        outputs[Path('prompts/categories') / (category + '.md')] = '\n\n'.join(body)

    count = len(records)
    featured = []
    for category in CATEGORIES:
        authors = {}
        selected = []
        priority = {value: i for i, value in enumerate(README_FEATURED[category])}
        for r in sorted(records, key=lambda row: priority.get(row['id'], len(priority))):
            author = r['source']['author']
            if r['category'] != category or authors.get(author, 0) >= 2:
                continue
            selected.append(r)
            authors[author] = authors.get(author, 0) + 1
            if len(selected) == 5:
                break
        featured.extend(selected)
    for zh in [False, True]:
        locale = '/zh' if zh else ''
        parts = ['<p align="center">\n  <img src="./assets/readme-hero.png" alt="MOSS-Image Prompt Gallery by BeatAPI" width="100%" />\n</p>',
                 '# Awesome MOSS-Image Prompts',
                 (f'精选 **{count} 组 MOSS-Image 图片与完整提示词**，涵盖海报、产品、人像、插画等用途。由 [BeatAPI](https://beatapi.io) 整理。' if zh else
                  f'**{count} MOSS-Image examples with images, complete prompts and generation settings.** Posters, products, portraits, illustration and more. Curated by [BeatAPI](https://beatapi.io).'),
                 (f'**[在线图库](https://beatapi.io{locale}/moss-image-prompts)** · **[全部 {count} 条](./prompts/README.md)** · **[English](./README.md)** · **[下载素材包](https://github.com/BeatAPI/awesome-moss-image-prompts/releases/latest)** · **[投稿](./CONTRIBUTING.md)**' if zh else
                  f'**[Live gallery](https://beatapi.io/moss-image-prompts)** · **[All {count} prompts](./prompts/README.md)** · **[中文](./README.zh-CN.md)** · **[Download ZIP](https://github.com/BeatAPI/awesome-moss-image-prompts/releases/latest)** · **[Contribute](./CONTRIBUTING.md)**'),
                 '## 按用途浏览' if zh else '## Browse by use case',
                 ('| 分类 | 案例 |\n| --- | ---: |\n' + '\n'.join(rows_zh)) if zh else
                 ('| Collection | Examples |\n| --- | ---: |\n' + '\n'.join(rows)),
                 '## 图片与提示词' if zh else '## Image & prompt gallery']
        parts.extend(example(r, i, zh) for i, r in enumerate(featured, 1))
        parts += [f'**[Browse all {count} examples →](./prompts/README.md)**', '## More from BeatAPI',
                  '[MiniMax H3](https://github.com/BeatAPI/awesome-minimax-h3-prompts) · [Seedance 2.5](https://github.com/BeatAPI/awesome-seedance-2-5-prompts) · [All galleries](https://beatapi.io/gallery)',
                  '[Contributing](./CONTRIBUTING.md) · [License](./LICENSE.md) · [JSON catalog](./prompts/catalog.json)']
        outputs[Path('README.zh-CN.md' if zh else 'README.md')] = '\n\n'.join(parts)

    index = [f'# All {count} MOSS-Image prompts', '[Live gallery](https://beatapi.io/moss-image-prompts) · [Featured examples](../README.md)',
             '| Collection | Examples |\n| --- | ---: |\n' + '\n'.join(row.replace('(prompts/', '(') for row in rows)]
    for category, (label, _) in CATEGORIES.items():
        table = ['| Image & complete prompt | Format |', '| --- | --- |']
        table.extend(f'| [{r["title"].replace("|", "—")}](./{r["slug"]}.md) | {"JSON" if r["promptFormat"] == "layout" else "Text"} |'
                     for r in records if r['category'] == category)
        index += [f'## {label}', '\n'.join(table)]
    outputs[Path('prompts/README.md')] = '\n\n'.join(index)
    return {p: '\n'.join(line.rstrip() for line in text.splitlines()).rstrip() + '\n' for p, text in outputs.items()}


if __name__ == '__main__':
    catalog = json.loads((ROOT / 'sources/verified.json').read_text())
    outputs = build(catalog)
    for path, text in outputs.items():
        dest = ROOT / path
        if '--check' in sys.argv:
            if not dest.exists() or dest.read_text() != text:
                raise SystemExit('Stale generated file: ' + str(path))
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
    print(json.dumps({'examples': len(catalog['prompts']), 'generatedFiles': len(outputs), 'check': 'passed'}))
