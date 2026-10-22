# Winter walk — illustrated couple

[Gallery](https://beatapi.io/prompts/moss-image/watanabe-akio-desaturated-and-low-contrast-poster-illustration-of-abbee75e) · [Source](https://civitai.com/images/146126481)

![Winter walk — illustrated couple](https://media.beatapi.io/prompt-gallery/moss-image/35cce68b3bd8ac8f/image.webp)

## Prompt

~~~~text
@watanabe akio, desaturated and low contrast poster illustration of a couple in love on a chill and snowy winter day. They are walking handholdingly through a snowy forest near a frozen lake.
~~~~

## Negative prompt

~~~~text
low quality, worst quality, low res, ugly, extra digit, fewer digits, disfigured, deformed body, malformed limbs, adversial noise, jpeg artifacts, greyscale, comic, manga, monochrome,
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 832,
  "height": 1248,
  "seed": 632,
  "steps": 15,
  "sampler_name": "Euler",
  "cfg": 3,
  "scheduler": "simple",
  "denoise": 1,
  "variant": "Base"
}
~~~~

LoRA: `moss dmd v3.safetensors (weight 1)`, `moss watanabe ep19.safetensors (weight 0.8)`
