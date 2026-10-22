# Urban jungle — botanical illustration

[Gallery](https://beatapi.io/prompts/moss-image/a-friendly-sketch-depicts-a-young-woman-with-a-slim-build-medium--308eb194) · [Source](https://civitai.com/images/146348752)

![Urban jungle — botanical illustration](https://media.beatapi.io/prompt-gallery/moss-image/38bef2263a117b63/image.webp)

## Prompt

~~~~text
A friendly sketch depicts a young woman with a slim build, medium-brown skin, and straight black hair cut just below her jaw, standing within a greenhouse overtaken by enormous tropical plants. She is positioned in the center foreground, carefully lifting one huge heart-shaped leaf aside with both hands while peering directly at the viewer through the dense greenery with an expression of delighted curiosity. She wears a loose white button-up shirt tucked into high-waisted khaki shorts. The setting is a vast, humid space where moisture beads cling to the glass walls and broad leaves, and shafts of pale sunlight cut through hanging vines and drifting mist. The composition frames her against a backdrop of towering foliage that fills the background, creating a sense of enclosure and wonder. The color palette is dominated by lush greens and earthy tones, punctuated by the bright white of her shirt and the soft, golden light filtering through the canopy.
~~~~

## Negative prompt

~~~~text
bad quality, bad eyes, worst quality, bad anatomy, watermark, jpeg artifact, wet, water, cum
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1184,
  "height": 1776,
  "seed": 42701,
  "steps": 10,
  "sampler_name": "Euler",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `friendlysketch-moss.safetensors (weight 1)`, `lodestones_8stepDMD-v2-pointsevenstrength.safetensors (weight 0.7)`
