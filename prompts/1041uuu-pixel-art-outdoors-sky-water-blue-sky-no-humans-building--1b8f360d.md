# Riverside skyline in pixel art

[Gallery](https://beatapi.io/prompts/moss-image/1041uuu-pixel-art-outdoors-sky-water-blue-sky-no-humans-building--1b8f360d) · [Source](https://civitai.com/images/146242435)

![Riverside skyline in pixel art](https://media.beatapi.io/prompt-gallery/moss-image/dac8aace06b31e77/image.webp)

## Prompt

~~~~text
@1041uuu, pixel_art, outdoors, sky, water, blue_sky, no_humans, building, scenery, reflection, city, cityscape, bridge, river, skyscraper, reflective_water, skyline, jaggy_lines, year 2018
~~~~

## Negative prompt

~~~~text
aliasing, blurry,
worst quality, bad anatomy, watermark, jpeg artifact,
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1024,
  "height": 1536,
  "seed": 1085367944265127,
  "steps": 8,
  "sampler_name": "er_sde",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `sft_lora_latest.safetensors (weight 0.7)`, `@1041uuu_v0.0.0_moss_1700.safetensors (weight 1.5)`
