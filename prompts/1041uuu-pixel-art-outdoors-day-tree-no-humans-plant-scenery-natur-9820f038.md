# Protect the ocean — pixel-art poster

[Gallery](https://beatapi.io/prompts/moss-image/1041uuu-pixel-art-outdoors-day-tree-no-humans-plant-scenery-natur-9820f038) · [Source](https://civitai.com/images/146242708)

![Protect the ocean — pixel-art poster](https://media.beatapi.io/prompt-gallery/moss-image/3c0db34272a64850/image.webp)

## Prompt

~~~~text
@1041uuu, pixel_art, outdoors, day, tree, no_humans, plant, scenery, nature, forest, sign, bush, bamboo, road_sign, japanese_text, jaggy_lines, year 2023,

A pixel art illustration of a rectangular outdoor sign standing in a dense green forest. The sign has a bright blue main panel and a reddish-brown bottom strip. On the blue panel are simple pixel-art fish icons: a light blue fish in the upper left, a pair of light blue fish in the center, and a white fish on the right side. Small light green grass-like pixel clusters are placed along the bottom edge of the blue area. The reddish-brown strip at the bottom features light blue Japanese text reading "海をきれいにしよう！！". The sign is mounted on two vertical blue metal poles. The background is filled with lush green foliage, brown tree trunks and branches, creating a dense forest atmosphere. Clean pixel art style with bright colors and soft dithering.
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
  "seed": 800571250776821,
  "steps": 8,
  "sampler_name": "er_sde",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `sft_lora_latest.safetensors (weight 0.7)`, `@1041uuu_v0.0.0_moss_1700.safetensors (weight 1.5)`
