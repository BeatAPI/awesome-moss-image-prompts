# Robotic bee mascot

[Gallery](https://beatapi.io/prompts/moss-image/a-vibrant-surreal-3d-rendered-illustration-of-an-anthropomorphic--f15ca299) · [Source](https://civitai.com/images/145899953)

![Robotic bee mascot](https://media.beatapi.io/prompt-gallery/moss-image/fb6716e5c68d0ae5/image.webp)

## Prompt

~~~~text
a vibrant, surreal 3D-rendered illustration of an anthropomorphic bee-robot character perched on a small
chopper-style motorcycle. The creature has an exaggerated, friendly-yet-fanged grin showing rows of sharp white
teeth, two enormous glossy black eyes that reflect a forest scene, and a yellow, black-spotted face decorated with
graffiti-style black scribbles and pink-and-red paint splatters. Fuzzy cream-colored fur frames its face and
covers its limbs, while its abdomen shows classic black-and-yellow bee stripes. Its torso and arms are built in a
steampunk manner, with a leather harness, brass gears, coiled hoses, and jointed mechanical hands gripping the
handlebars.

Rising from the top of its head is a miniature city skyline of dense skyscrapers and buildings, and long wire-like
antennae radiate outward, each tipped with a glowing amber orb that resembles a firefly or small light bulb.
Translucent, veined insect wings spread out behind it.

The motorcycle is a compact retro chopper with a single round illuminated headlight, brass and gold accents, a
knobby front tire, and exposed mechanical details. It rests on a bed of smooth gray pebbles and gravel. The
background is a softly blurred (bokeh) garden filled with daisies and pink and orange flowers, green foliage, and
a patch of blue sky, giving the whole scene a bright, whimsical, and dreamlike quality.
Text in the bottom of the image "with 8 steps lora"
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1088,
  "height": 1984,
  "seed": 42,
  "steps": 8,
  "sampler_name": "Euler",
  "cfg": 3,
  "scheduler": "sgm_uniform",
  "generation_width": 1088,
  "generation_height": 1984,
  "denoise": 1
}
~~~~

LoRA: `moss_image_turbo_lora.safetensors (weight 1)`
