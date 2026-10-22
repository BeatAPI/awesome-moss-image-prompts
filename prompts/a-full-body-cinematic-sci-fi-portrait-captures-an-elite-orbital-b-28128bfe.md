# Engineer in a science-fiction workshop

[Gallery](https://beatapi.io/prompts/moss-image/a-full-body-cinematic-sci-fi-portrait-captures-an-elite-orbital-b-28128bfe) · [Source](https://civitai.com/images/146254255)

![Engineer in a science-fiction workshop](https://media.beatapi.io/prompt-gallery/moss-image/3c7ada099f5b8280/image.webp)

## Prompt

~~~~text
A full body cinematic sci-fi portrait captures an elite orbital botanist standing amidst lush bioengineered flora within high-tech hydroponic domes on Lunar Station Prime; she has warm olive skin with faint shimmering gold nanotech markings along her collarbone and temples. Her curly copper hair is tied back in a messy knot, revealing intense emerald eyes reflecting the glowing violet nutrient lines of nearby vats while wearing an elegant yet functional charcoal gray bodysuit made of high-compression fabric paired over matching cargo pants tucked into heavy leather work boots with integrated heaters; she wears bronze toned metal rings and amber beads. She leans thoughtfully against her automated misting console as a soft teal holographic interface floats before them, casting atmospheric light across the scene during early morning shift when artificial sunlight filters through reinforced glass panels to create long shadows on mossy green surfaces under dim orange emergency lights in one distant wing of an industrial complex nearby while she holds several translucent hydroponic seeds. The photograph is shot with high-end editorial precision using a 35mm lens, capturing realistic skin pores and fine fabric textures against the backdrop showing various robotic arms moving cargo containers across sleek metallic corridors filled with condensation from humidity controls to evoke deep atmospheric depth in this desolate lunar outpost setting rendered as hyperrealistic photography focusing on authentic materials like brushed steel glass tubing.
<lora:MOSS_Image_SFT_8_steps_dmd_v0.1:1.0> <lora:Animosity_MOSS LoRA:0.8>
~~~~

## Negative prompt

~~~~text
blurry, deformed, low quality, worst quality, bad anatomy, watermark, jpeg artifact
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 832,
  "height": 1216,
  "seed": 1005088361875714,
  "steps": 8,
  "sampler_name": "er_sde SGM Uniform",
  "cfg": 1,
  "clip_skip": 1,
  "generation_width": 416,
  "generation_height": 608,
  "variant": "SFT"
}
~~~~

LoRA: `Moss Image Turbo LoRas / Moss_SFT_8_steps_dmd_v0.1 (weight 1)`, `Animosity LoRA / v1.0 MOSS (weight 0.8)`, `MOSS_Image_SFT_8_steps_dmd_v0.1 (weight 1)`
