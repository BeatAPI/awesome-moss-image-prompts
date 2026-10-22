# MOSS — pixel-art boy and Shiba Inu

[Gallery](https://beatapi.io/prompts/moss-image/1041uuu-pixel-art-dithering-jaggy-lines-limited-palette-year-2015-821a3f3c) · [Source](https://civitai.com/images/146242315)

![MOSS — pixel-art boy and Shiba Inu](https://media.beatapi.io/prompt-gallery/moss-image/8cc64904136ccbc5/image.webp)

## Prompt

~~~~text
@1041uuu, pixel art, dithering, jaggy lines, limited palette, year 2015,
1girl, solo, short hair, skirt, black hair, sitting, school uniform, flower, outdoors, sky, day, serafuku, cloud, sailor collar, bag, blue sky, plant, scenery, red neckerchief, city, cityscape, rainbow, power lines, utility pole, skyline, 1animal, dog, shiba inu,
perspective, foreshortening, vanishing point, from above, close-up, cheek-to-cheek, cheek press, looking at viewer, v, smile, one eye closed, selfie, reaching towards viewer,

The title floats in the sky, turning into clouds: "MOSS v0.0.0".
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
  "seed": 996324823550225,
  "steps": 8,
  "sampler_name": "er_sde",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `sft_lora_latest.safetensors (weight 0.7)`, `@1041uuu_v0.0.0_moss_1700.safetensors (weight 1.5)`
