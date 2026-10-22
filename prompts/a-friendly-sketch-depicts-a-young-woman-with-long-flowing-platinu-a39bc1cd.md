# Friendly witch at a bubbling cauldron

[Gallery](https://beatapi.io/prompts/moss-image/a-friendly-sketch-depicts-a-young-woman-with-long-flowing-platinu-a39bc1cd) · [Source](https://civitai.com/images/146390236)

![Friendly witch at a bubbling cauldron](https://media.beatapi.io/prompt-gallery/moss-image/a232826e1b51369d/image.webp)

## Prompt

~~~~text
A friendly sketch depicts a young woman with long, flowing platinum blonde hair, dressed in a cute witch costume featuring a form-fitting black velvet bodice, sheer lace sleeves, and a tattered silk skirt. She is sitting at a wrought-iron cafe table on the outside of a coffee shop on a street decorated with halloween pumpkins and strings of marigold flowers and festive lights and papel picado strung across the storefronts.

The young woman bends over the table, where her cup of coffee sits steaming to one side. On the table is a partially completed garment that she is knitting out of thick purple yarn. The knitting needles have been set down, and the young witch is bent close to welcome a visitor: a spectral kitty has jumped up  on the table to play with the sphere of purple yarn, and is batting at the yarn with a ghostly paw, with a cute fierce kittenish determined face. The young witch is delighted, reaching out one hand in an attempt to pet the ghostly kitty cat.
~~~~

## Negative prompt

~~~~text
water, wetness, droplets, liquid, worst quality, bad anatomy, watermark, jpeg artifact
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1456,
  "height": 1456,
  "seed": 42737,
  "steps": 15,
  "sampler_name": "Euler",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `friendlysketch-moss.safetensors (weight 1)`, `lodestones_8stepDMD-v2-pointsevenstrength.safetensors (weight 0.7)`
