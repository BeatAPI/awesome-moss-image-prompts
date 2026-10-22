# Golden-hour portrait on a train

[Gallery](https://beatapi.io/prompts/moss-image/summary-meta-horizontal-composition-single-character-quiet-passen-badd72a5) · [Source](https://civitai.com/images/146366589)

![Golden-hour portrait on a train](https://media.beatapi.io/prompt-gallery/moss-image/e84dcf80e0f36385/image.webp)

## Prompt

~~~~text
"summary":
    "meta": [
      "horizontal composition",
      "single character",
      "quiet passenger bus interior",
      "sleeping beside a window",
      "short dark hair",
      "gray tracksuit",
      "mostly empty seats",
      "black backpack",
      "urban apartment buildings",
      "golden evening sunlight"
    ],
    "canvas": "single",
    "caption": "A short-haired girl sleeps beside the left window of a mostly empty passenger bus during golden hour. She sits near the lower center-left, her head tilted toward the window, eyes closed, shoulders relaxed, and hands resting together in her lap. She wears a gray zip-front tracksuit jacket with dark navy shoulder panels, pale shoulder accents, and a small circular nonverbal chest emblem. Rows of dark blue-gray seats with cream headrest covers recede toward the back of the bus. A black backpack with crossed elastic cords rests upright on the adjacent seat to her right. Large windows line both sides, framed by gathered dark curtains and warm beige fabric. Outside, tall residential buildings and slender trees glow in low golden sunlight. Broad diagonal bands of light cross the headrest covers, the girl's shoulders, and the surrounding seats, while the aisle and ceiling remain in deep warm shadow. No text, letters, numbers, logos, signatures, or watermarks."
  ,
  "items": [

      "label": "character",
      "caption": "A girl sits alone beside the left window in the foreground, visible from her head to her lap and cropped by the lower edge. Her head inclines gently toward the window, with her chin slightly lowered and eyes fully closed. Her short dark brown bob has thick bangs covering the forehead and tapered ends beside the jaw. Her mouth is relaxed, her shoulders slump softly, and both hands rest loosely together in her lap.",
      "bbox": [-101, -147, 338, 102]
    ,

      "label": "object",
      "caption": "A gray zip-front tracksuit jacket has a folded standing collar, dark navy sections along the shoulders and sleeves, and pale cream accents across the shoulder tops. The center zipper descends toward the lap. A small circular geometric emblem appears on the viewer's right chest without letters or numbers. Loose folds collect around the elbows, waist, and resting hands.",
      "bbox": [56, -136, 338, 103]
    ,

      "label": "object",
      "caption": "Rows of upholstered passenger seats extend from the foreground into the distance. Their dark blue-gray fabric has subtle narrow horizontal bands, and pale cream rectangular headrest covers hang over the upper backs. Rounded dark armrests divide the seats. The nearest headrests occupy the center and right, while repeated smaller covers lead toward the rear window.",
      "bbox": [-165, -49, 338, 600]
    ,

      "label": "object",
      "caption": "A black backpack rests upright on the seat immediately to the girl's right. It has a rounded rectangular shape, a curved top handle, layered zippered compartments, and crossed elastic cords threaded through loops on the front. Its lower section is cropped by the image edge. Keep the bag plain and free of branding.",
      "bbox": [99, 220, 338, 421]
    ,

      "label": "object",
      "caption": "Large bus windows fill the left side, separated by dark vertical frames. Gathered curtains hang beside the panes, combining warm beige illuminated folds and deep charcoal shaded sections. A curtain tie holds the fabric near the girl's head. The lower window panels carry faint reflections of the interior seats and outside foliage.",
      "bbox": [-338, -600, 338, -88]
    ,

      "label": "object",
      "caption": "Additional rectangular windows run along the right side of the bus, with dark gathered curtains between them. The long ceiling contains recessed panels and overhead shelving or structural channels that converge toward the far end. A small rear window reveals distant sunlit apartment towers. Keep the interior fixtures free of signs and writing.",
      "bbox": [-338, -122, 38, 600]
    ,

      "label": "object",
      "caption": "Outside the windows, tall pale-yellow and beige apartment buildings rise behind rows of slender trees. Repeated dark window openings mark the residential towers. Dense green and ochre foliage fills the lower-left exterior view, while narrow treetops appear between buildings on the right. The distant sky is muted blue-gray.",
      "bbox": [-338, -600, 210, 600]
    ,

      "label": "object",
      "caption": "Low golden evening sunlight enters through the side windows, illuminating the apartment facades, tree edges, curtains, and cream headrest covers. Strong diagonal window-frame shadows cross the nearest seats. A narrow warm patch touches the girl's face and shoulders, while her jacket, the backpack, and the lower bus interior remain shaded. Preserve the quiet, nearly empty atmosphere and long view through the rows of seats.",
      "bbox": [-338, -600, 338, 600]

  ],
  "bbox_coord_space": "abs_centralized",
  "bbox_format": "yxyx"
~~~~

## Negative prompt

~~~~text
mutated,missing limb,malformed hands,cross-eyed,mutated hands and fingers,malformed limbs,mutation,ugly,floating limbs,bad hands,missing fingers,disconnected limbs,disfigured,poorly drawn face,extra limb,fused fingers,too many fingers,extra arms,skin blemishes,skin spots,mutated hands,extra legs,bad feet,poorly drawn hands,acnes,deformed,logo,grayscale,monochrome,signature,worstquality,blurry,low quality,watermark,cropped,bad anatomy,sketches,bad proportions,out of focus,lowres,normal quality,username,text
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1024,
  "height": 1536,
  "seed": 241385614293006,
  "steps": 8,
  "sampler_name": "Euler",
  "cfg": 3,
  "scheduler": "sgm_uniform",
  "generation_width": 1024,
  "generation_height": 1536,
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `MOSS_Image_SFT_8_steps_dmd_v0.1.safetensors (weight 1)`
