# Mechanic in a cluttered workshop

[Gallery](https://beatapi.io/prompts/moss-image/heavyset-compact-man-with-a-round-face-thick-facial-hair-tired-ge-aa2ff9b9) · [Source](https://civitai.com/images/146399827)

![Mechanic in a cluttered workshop](https://media.beatapi.io/prompt-gallery/moss-image/e7edf9f2db4dcda7/image.webp)

## Prompt

~~~~text
Heavyset compact man with a round face, thick facial hair, tired gentle eyes, and gruff warmth. He stands in a dimly lit garage, surrounded by tools, coiled hoses, and the metallic scent of machinery. His black polo shirt and cargo shorts are slightly worn, dusted with the day’s work. Overhead fluorescent lights create sharp highlights on his beard and soft shadows across his face. His expression is steady, grounded, unpolished, carrying lived‑in masculinity without aggression. Photorealistic, 4k, gritty but warm composition. Emotional tone: gruff but gentle. Composition: garage / workshop. Lighting: cool industrial light with warm undertones.
<lora:moss_image_sft_4_steps_lora_v2_600_avg_rank_72_bf16:1><lora:fatmannaked_Moss_V1:0.8><lora:grainscape_moss:0.6>
~~~~

## Negative prompt

~~~~text
blurry, dark, anime, cartoon, expressionless
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1216,
  "height": 1728,
  "seed": 3193159028,
  "steps": 6,
  "sampler_name": "Euler",
  "cfg": 1.5,
  "generation_width": 1216,
  "generation_height": 1728,
  "schedule_type": "Simple"
}
~~~~

LoRA: `GrainScape UltraReal / v1.0 Moss`, `Moss Image Turbo LoRas / MOSS_Image_SFT_4_steps_v2`, `Fatmannaked_K2 / fatmannaked_Moss_v1.0`, `moss_image_sft_4_steps_lora_v2_600_avg_rank_72_bf16 (weight 1)`, `fatmannaked_Moss_V1 (weight 0.8)`, `grainscape_moss (weight 0.6)`
