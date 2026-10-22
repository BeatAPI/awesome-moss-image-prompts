# Reading on a train

[Gallery](https://beatapi.io/prompts/moss-image/a-young-caucasian-woman-in-a-slytherin-hogwarts-uniform-wearing-a-e0a45fcf) · [Source](https://civitai.com/images/146068302)

![Reading on a train](https://media.beatapi.io/prompt-gallery/moss-image/17e7a5cabc396c73/image.webp)

## Prompt

~~~~text
A young caucasian woman in a Slytherin Hogwarts uniform: wearing a black choker and black hoop earrings, long platinum-blonde straight hair flowing over her shoulders with light asymmetrical bangs, green eyes, porcelain skin, fine facial features, aristocratic beauty, sharp and delicate features, black robe, grey sweater, grey pleated skirt, black pantyhose, black nails, refined sensuality.

The young woman is reading a book, inside a train, sitting in a seat, with natural trees outside the large window. front view, looking at viewer, knees, bag, hyperrealistic,
~~~~

## Negative prompt

~~~~text
worst quality, low quality, bad anatomy, watermark, jpeg artifact, blurry, sepia, sketch,
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1024,
  "height": 1536,
  "seed": 910904343334645,
  "steps": 50,
  "sampler_name": "Euler",
  "cfg": 3,
  "scheduler": "sgm_uniform",
  "generation_width": 1024,
  "generation_height": 1536,
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `nicegirls_v2_moss.safetensors (weight 1)`
