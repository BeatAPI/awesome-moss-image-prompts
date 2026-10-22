# Structured layout — layout

[Open interactive example](https://beatapi.io/prompts/moss-image/structured-layout-layout-ffaa96be) · [Original post](https://www.reddit.com/r/StableDiffusion/comments/1x7kc3o/mossimage_5b_apache_20_on_a_12_gb_rtx_3060_int8/)

![Structured layout — layout](https://media.beatapi.io/prompt-gallery/moss-image/eb40fd4d932c8f82/image.webp)

## Prompt

```json
{"summary":{"meta":["comic strip","four-panel manga","clean ink with flat pastel color"],"canvas":"multi_panel","caption":"A vertical four-panel comic strip with thin black gutters, drawn in clean ink lines with flat pastel colors. A small orange cat and an elderly robot with a dented teapot-shaped head share a tiny rooftop garden. The story reads top to bottom: the robot waters tomatoes, the cat knocks over the watering can, the robot looks at the puddle, then both sit together watching a rainbow form in the spray. Same characters, same outfits and same rooftop in every panel."},"items":[{"label":"character","caption":"Panel 1: the teapot-headed robot gently tilting a green watering can over tomato plants in terracotta pots, the orange cat watching from a brick ledge.","bbox":[-752,-496,-392,496]},{"label":"text","caption":"Round white speech bubble with black outline and hand-lettered comic font, pointing at the robot.","text":"Steady now...\nthree drops each.","bbox":[-728,48,-600,448]},{"label":"character","caption":"Panel 2: the cat mid-leap, paws outstretched, the watering can flying sideways with an arc of water, motion lines behind.","bbox":[-376,-496,-16,496]},{"label":"text","caption":"Large bold jagged sound-effect lettering in orange, slightly rotated.","text":"CLANG!","bbox":[-344,128,-216,464]},{"label":"character","caption":"Panel 3: close-up of the robot staring down at a wide puddle, one sweat-drop beside its head, the cat sheepishly peeking from behind a pot.","bbox":[0,-496,360,496]},{"label":"text","caption":"Small rectangular narration box with cream background in the top-left of the panel.","text":"A long silence.","bbox":[24,-464,96,-144]},{"label":"character","caption":"Panel 4: wide shot of robot and cat sitting side by side on the ledge seen from behind, a small rainbow arching over the wet garden, warm late-afternoon light.","bbox":[376,-496,752,496]},{"label":"text","caption":"Tiny heart-shaped thought bubble above the cat.","text":"worth it","bbox":[400,80,480,288]}],"bbox_coord_space":"abs_centralized","bbox_format":"yxyx"}
```

## Negative prompt

```text
nsfw, worst quality, bad anatomy, watermark, jpeg artifact
```

## Generation facts

```json
{
  "model": "MOSS-Image",
  "variant": "SFT",
  "width": 1024,
  "height": 1536,
  "seed": 42,
  "steps": 50,
  "cfg": 3.0,
  "sampler_name": "euler",
  "scheduler": "sgm_uniform"
}
```

Creator: **mearbode** on reddit. Prompt evidence: `original-image-metadata`.

Unspecified settings were not published or could not be recovered. Creator media rights are retained; attribution is not commercial reuse permission.
