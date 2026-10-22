# Winter scarf in clean anime linework

[Gallery](https://beatapi.io/prompts/moss-image/best-quality-highres-anime-illustration-anime-coloring-cel-shadin-780aa363) · [Source](https://civitai.com/images/146299839)

![Winter scarf in clean anime linework](https://media.beatapi.io/prompt-gallery/moss-image/8a8954d28c70d7d7/image.webp)

## Prompt

~~~~text
best quality, highres, anime illustration, anime coloring, cel shading, clean lineart, flat color, winter coat, long beige coat, red scarf, white mittens, earmuffs, standing, upper body, hands cupped near mouth, visible breath, blush, eyes half closed, anime background, snowy street, falling snow, streetlights, evening, cold blue tones

gnonno \(tower of fantasy\), huge ahoge, blue eyes, grey hair, gradient eyes, black earrings, hairpin, single hair streak, blue streak, long hair, pink eyeshadow, hairclip, symbol-shaped pupils,blush,
~~~~

## Negative prompt

~~~~text
nsfw, worst quality, bad anatomy, watermark, jpeg artifact
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1312,
  "height": 1776,
  "seed": 683114111947033,
  "steps": 8,
  "sampler_name": "res_multistep",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "Base"
}
~~~~

LoRA: `moss_image_sft_4_steps_lora_v2_600_avg_rank_72_bf16.safetensors (weight 1)`, `GnonnoMossV1M4.safetensors (weight 1)`
