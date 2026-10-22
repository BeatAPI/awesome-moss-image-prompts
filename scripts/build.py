#!/usr/bin/env python3
"""Build the public gallery from source-verified creator records."""
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent.parent
CATEGORIES={'typography':'Text & posters','nature':'Nature & wildlife','product':'Products & advertising','layout':'JSON layout','portrait':'Portraits & fashion','architecture':'Architecture & spaces','illustration':'Art & illustration','anime':'Anime & comics','creative':'Creative concepts','cinematic':'Cinematic photography'}

def validate(catalog):
    records=catalog['prompts']
    if len(records)<200:raise ValueError('At least 200 verified examples are required')
    for field in ['id','slug','promptSha256']:
        if len({r[field] for r in records})!=len(records):raise ValueError('Duplicate '+field)
    if {r['source']['platform'] for r in records}!={'x','reddit'}:raise ValueError('Both platforms are required')
    images=set()
    for r in records:
        normalized=re.sub(r'\s+',' ',r['prompt']).lower()
        if hashlib.sha256(normalized.encode()).hexdigest()!=r['promptSha256']:raise ValueError('Prompt digest mismatch '+r['id'])
        if r['image']['originalSha256'] in images:raise ValueError('Duplicate source image')
        images.add(r['image']['originalSha256'])
        if not r['source']['author'] or not re.match(r'https://(?:x.com|www.reddit.com)/',r['source']['url']):raise ValueError('Missing original source')
        if r['image']['width']<=0 or r['image']['height']<=0:raise ValueError('Invalid dimensions')
        if r['rights']['commercialReuse']!='not-confirmed':raise ValueError('Creator reuse permission must not be inferred')
    return records

def build(catalog):
    records=validate(catalog)
    outputs={Path('prompts/catalog.json'):json.dumps(catalog,ensure_ascii=False,indent=2)+'\n'}
    for r in records:
        source=r['source'];image=r['image']
        code='json' if r['prompt'].lstrip().startswith('{') else 'text'
        body=f"# {r['title']}\n\n[Open interactive example](https://beatapi.io/prompts/moss-image/{r['slug']}) · [Original post]({source['url']})\n\n![{r['title']}]({image['url']})\n\n## Prompt\n\n```{code}\n{r['prompt']}\n```\n"
        if r['negativePrompt']:body+='\n## Negative prompt\n\n```text\n'+r['negativePrompt']+'\n```\n'
        settings={'model':'MOSS-Image','variant':r['variant'],'width':image['width'],'height':image['height'],**r['settings']}
        body+='\n## Generation facts\n\n```json\n'+json.dumps(settings,ensure_ascii=False,indent=2)+'\n```\n'
        if r['loras']:body+='\nLoRA files reported in source: '+', '.join('`'+x+'`' for x in r['loras'])+'.\n'
        body+=f"\nCreator: **{source['author']}** on {source['platform']}. Prompt evidence: `{source['promptLocation']}`.\n"
        if source.get('promptUrl'):body+=f"\n[Original prompt]({source['promptUrl']})\n"
        body+='\nUnspecified settings were not published or could not be recovered. Creator media rights are retained; attribution is not commercial reuse permission.\n'
        outputs[Path('prompts')/(r['slug']+'.md')]=body
    for category,label in CATEGORIES.items():
        selected=[r for r in records if r['category']==category]
        body=f'# {label}\n\n[Gallery](https://beatapi.io/moss-image-prompts) · [All categories](../../README.md)\n\n'
        for r in selected:body+=f"### [{r['title']}](../{r['slug']}.md)\n\n[![{r['title']}]({r['image']['thumbnail']})](../{r['slug']}.md)\n\nBy [{r['source']['author']}]({r['source']['url']}) · {r['variant']} · {r['image']['width']}×{r['image']['height']}\n\n"
        outputs[Path('prompts/categories')/(category+'.md')]=body
    categories='\n'.join(f"| [{label}](prompts/categories/{key}.md) | {sum(r['category']==key for r in records)} |" for key,label in CATEGORIES.items())
    x=sum(r['source']['platform']=='x' for r in records);reddit=len(records)-x
    intro=f"# Awesome MOSS-Image Prompts\n\n**{len(records)} source-verified image–prompt examples**, curated by [BeatAPI](https://beatapi.io).\n\n[Browse the interactive gallery](https://beatapi.io/moss-image-prompts) · [中文说明](README.zh-CN.md) · [JSON catalog](prompts/catalog.json) · [Official MOSS-Image](https://github.com/OpenMOSS/MOSS-Image)\n\nComplete prompts beside actual creator images: {x} examples from X and {reddit} from Reddit. Photography, posters, product visuals, anime, illustration and structured layouts.\n\n## Browse by use case\n\n| Collection | Examples |\n| --- | ---: |\n{categories}\n\n## Featured examples\n\n"
    featured=[]
    for category in CATEGORIES:
        candidate=next((r for r in records if r['category']==category),None)
        if candidate:featured.append(candidate)
    for r in featured:intro+=f"### [{r['title']}](prompts/{r['slug']}.md)\n\n[![{r['title']}]({r['image']['thumbnail']})](prompts/{r['slug']}.md)\n\n[{r['source']['author']}]({r['source']['url']}) · [Prompt & settings](prompts/{r['slug']}.md)\n\n"
    intro+='## What is verified?\n\nEach entry pairs an image with a prompt in its original post, the same creator’s thread, or the ComfyUI generation metadata embedded in the original PNG. Model identity is checked against the source and the connected generation graph. Unknown settings remain unknown. Multiple outputs of one prompt count once; reposts and duplicate images are excluded. Source verification is not independent reproduction or a performance benchmark.\n\n## Use the collection\n\n1. Open an example and copy its complete positive prompt.\n2. Check the Base/SFT version, negative prompt, dimensions and any reported LoRAs or settings.\n3. Run it with the [official tools](https://github.com/OpenMOSS/MOSS-Image). Preserve JSON layout coordinates and canvas dimensions together.\n4. Check creator permission before reusing their images in marketing. You can use this gallery to study prompts and plan new work; this collection does not grant blanket commercial rights to community media.\n\nThe gallery does not imply that MOSS-Image generation is offered through BeatAPI.\n\n## Contribute and maintain\n\nRead [CONTRIBUTING.md](CONTRIBUTING.md). `sources/verified.json` is canonical in this repository; `python3 scripts/build.py` generates the JSON export, example pages and category indexes. Run `python3 scripts/build.py --check` before submitting.\n\n## Rights and attribution\n\nGallery code is MIT licensed. Creator prompts and images retain their respective rights; no blanket license is granted to third-party content. Original source links and creator credits accompany every record. See [LICENSE.md](LICENSE.md).\n\n## Related galleries\n\n[MiniMax H3 video prompts](https://github.com/BeatAPI/awesome-minimax-h3-prompts) · [Seedance 2.5 video prompts](https://github.com/BeatAPI/awesome-seedance-2-5-prompts) · [All BeatAPI galleries](https://beatapi.io/gallery)\n'
    outputs[Path('README.md')]=intro
    outputs[Path('README.zh-CN.md')]=f'# Awesome MOSS-Image 提示词库\n\n精选 **{len(records)} 条图片与提示词案例**：X {x} 条，Reddit {reddit} 条。\n\n[打开中文网站](https://beatapi.io/zh/moss-image-prompts) · [English](README.md) · [完整 JSON](prompts/catalog.json)\n\n每条案例都能查看结果图片、完整提示词、原作者、原帖及已知生成参数。支持自然语言与结构化 JSON；未公开的参数不猜测。\n\n## 分类\n\n'+categories.replace('| [','- [').replace(' | ',' — ').replace(' |','')+'\n\n## 来源核验\n\n提示词来自同一原帖、同作者线程，或原始 PNG 的 ComfyUI 元数据；图文一一对应。核验来源不等于已重新生成。重复提示词与转载不重复计数。\n\n## 营销使用\n\n可以浏览、复制提示词并据此规划创作。社区原图的权利归作者；用于营销活动前，需核对作者许可及适用的使用条款。仓库署名不等于商用授权。\n\n[投稿说明](CONTRIBUTING.md) · [许可证与作品权利](LICENSE.md)\n'
    return {p:"\n".join(line.rstrip() for line in text.splitlines()).rstrip()+"\n" for p,text in outputs.items()}

if __name__=='__main__':
    catalog=json.loads((ROOT/'sources/verified.json').read_text())
    outputs=build(catalog)
    for path,text in outputs.items():
        dest=ROOT/path
        if '--check' in sys.argv:
            if not dest.exists() or dest.read_text()!=text:raise SystemExit('Stale generated file: '+str(path))
        else:dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(text)
    print(json.dumps({'examples':len(catalog['prompts']),'generatedFiles':len(outputs),'check':'passed'}))
