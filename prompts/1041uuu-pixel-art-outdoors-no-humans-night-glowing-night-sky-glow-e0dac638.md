# Deer on a moonlit pixel-art road

[Gallery](https://beatapi.io/prompts/moss-image/1041uuu-pixel-art-outdoors-no-humans-night-glowing-night-sky-glow-e0dac638) · [Source](https://civitai.com/images/146242643)

![Deer on a moonlit pixel-art road](https://media.beatapi.io/prompt-gallery/moss-image/9e57cd35c6fcaeca/image.webp)

## Prompt

~~~~text
@1041uuu, pixel_art, outdoors, no_humans, night, glowing, night_sky, glowing_eyes, city, fence, road, lamppost, street, deer, jaggy_lines, year 2022, animal, animal_focus, multiple animals,

A dark and eerie pixel art night scene of a group of deer standing on a dimly lit road. Four to five pale gray deer with glowing white eyes are clustered on the left side of the frame, some facing forward and others turned slightly. On the far right, another slender deer stands in the distance beside a dark roadside railing or fence, its legs clearly positioned beneath its body and its head and neck forming a recognizable deer silhouette. Its head is raised, with its ears and slender legs faintly visible against the darkness. The distant deer must have anatomically correct deer proportions and a clearly recognizable four-legged animal silhouette, never resembling a human figure with raised or outstretched arms.

Behind the deer rises a dense forest of tall, thin black tree trunks, with multiple pairs of small glowing white animal eyes peering out from between the trees, suggesting unseen wildlife hidden deep in the forest. A curved light-colored road edge or path curves in from the bottom right, leading into the dark forest and creating a sense of depth.

The entire scene is rendered in a very dark, near-black color palette with muted purple-gray tones, subtle pale highlights on the deer, soft pixel dithering, and a lonely, unsettling atmosphere. Classic low-resolution pixel art style with clear square pixel edges, minimal detail, and a cohesive limited color palette.

All visible figures are deer or other animals. No humans, no human silhouettes, no humanoid figures, no human-shaped shadows, and no anthropomorphic animals. Preserve the eerie nighttime forest atmosphere, the group of deer on the left, the solitary distant deer on the far right, and the original composition. Every visible living figure must have recognizable animal anatomy and a natural deer posture.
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
  "seed": 390837597527348,
  "steps": 8,
  "sampler_name": "er_sde",
  "cfg": 1,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `sft_lora_latest.safetensors (weight 0.7)`, `@1041uuu_v0.0.0_moss_1700.safetensors (weight 1.5)`
