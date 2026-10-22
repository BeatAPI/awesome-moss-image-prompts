# Iridescent crow in the snow

[Gallery](https://beatapi.io/prompts/moss-image/astrodetailfx-4a00a0a9) · [Source](https://civitai.com/images/146293347)

![Iridescent crow in the snow](https://media.beatapi.io/prompt-gallery/moss-image/9168987253a4defb/image.webp)

## Prompt

~~~~text
AstroDetailFX. Create a realistic, carefully observed photograph with believable material structure, restrained natural sharpening and clear fine detail. Preserve physically plausible reflectivity, roughness and scale; the effect should improve tactile information without halos, crunchy outlines, excessive contrast or invented repeated patterns. A raven perches quietly on a frost-coated iron railing, seen in a close side portrait with its head near the upper right and tail extending diagonally toward the lower left. The bird's dark eye is alert, its beak closed and feathers naturally layered rather than spread in display. Fine frost crystals cling to the railing and a few feather tips, while the throat shows subtle blue-violet iridescence. Behind it, an empty winter allotment with bare canes and distant sheds falls into a pale blur. Cold early light from the left creates controlled sheen on smooth flight feathers and softer detail in downy neck feathers. Keep the claw grip anatomically plausible, separate the toes from the iron and preserve clean transitions between sharp beak, feather barbs and tiny ice structures. Avoid crushed black shadows; the test is whether dark organic detail survives without noise or harsh sharpening.
<lora:detail-enhancer-moss-v01-moss-image-base-epoch-10_714406f197:1>
~~~~

## Negative prompt

~~~~text
nsfw, nudity, worst quality, bad anatomy, watermark, jpeg artifact, extra fingers, fused hands, duplicate limbs
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1024,
  "height": 1024,
  "seed": 2610213336,
  "steps": 50,
  "sampler_name": "Euler",
  "cfg": 3,
  "generation_width": 1024,
  "generation_height": 1024,
  "denoise": "1.0",
  "schedule_type": "sgm_uniform",
  "variant": "SFT"
}
~~~~

LoRA: `Detail FX LoRA by Astroburner / v1.0`, `detail-enhancer-moss-v01-moss-image-base-epoch-10_714406f197 (weight 1)`
