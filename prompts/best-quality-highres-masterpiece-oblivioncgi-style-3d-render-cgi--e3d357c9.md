# Knight in blue and gold

[Gallery](https://beatapi.io/prompts/moss-image/best-quality-highres-masterpiece-oblivioncgi-style-3d-render-cgi--e3d357c9) · [Source](https://civitai.com/images/146160557)

![Knight in blue and gold](https://media.beatapi.io/prompt-gallery/moss-image/bcfac8a557da8090/image.webp)

## Prompt

~~~~text
best quality, highres, masterpiece, oblivioncgi style, 3d render, cgi, soft atmospheric lighting with volumetric haze,  realistic global illumination soft shadows,  . . The being wears a tattered, flowing blue robe that billows around its form, and a golden crown with jagged points sits atop its head, casting a faint glow. Its eyes are red and glowing with malevolence. The figure's right hand is extended forward, glowing with a blue, ethereal light, while its left hand grips a red-handled sword with a dark, metallic blade.
~~~~

## Negative prompt

~~~~text
worst quality, bad anatomy, watermark, jpeg artifact, missing arms, missing legs,
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1152,
  "height": 2016,
  "seed": 573577809,
  "steps": 12,
  "sampler_name": "exp_heun_2_x0_sde",
  "cfg": 3,
  "scheduler": "radiance_shift",
  "generation_width": 1152,
  "generation_height": 2016,
  "variant": "SFT"
}
~~~~

LoRA: `CGI style / Moss OblivionR`, `lora_latest_turbo (weight 0.7)`, `OblivionCGI (weight 1)`
