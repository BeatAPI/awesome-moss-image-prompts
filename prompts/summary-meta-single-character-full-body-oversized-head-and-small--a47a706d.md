# Chibi figurine on a studio pedestal

[Gallery](https://beatapi.io/prompts/moss-image/summary-meta-single-character-full-body-oversized-head-and-small--a47a706d) · [Source](https://civitai.com/images/146366221)

![Chibi figurine on a studio pedestal](https://media.beatapi.io/prompt-gallery/moss-image/2ea3c48093eff437/image.webp)

## Prompt

~~~~text
"summary":
    "meta": [
      "single character",
      "full body",
      "oversized head and small body",
      "fantasy outfit",
      "white background",
      "small display base"
    ],
    "canvas": "single",
    "caption": "A cheerful miniature fantasy heroine with an oversized head and a small body stands on an irregular blue-gray stone platform. She has pale cream-blonde hair, large golden-yellow eyes, rosy cheeks, and a tiny closed-mouth smile. Her fluffy hair includes rounded bangs, a tall curved cowlick, small side tufts, and long loosely gathered sections flowing beside and behind her body. Brown oval ornaments decorate both sides of her head. She wears a white and navy-blue fantasy uniform with pale blue edging, a red decorative knot at the chest, pointed overlapping skirt panels, white legwear, and small white boots. She poses as if taking a light step, with one foot extended forward and the other leg bent behind it. One hand is loosely curled near her chest while the other arm extends slightly outward. A blue rectangular bin stands behind her on the left, and two brown cardboard boxes are stacked behind her on the right. Small golden butterfly-shaped decorations float around her head. The surrounding background is plain white. No text, signature, logo, or watermark."
  ,
  "items": [

      "label": "object",
      "caption": "A plain white background with ample empty space around the character and the small platform. No distant scenery or additional furniture.",
      "bbox": [-576, -512, 576, 512]
    ,

      "label": "character",
      "caption": "A small fantasy heroine with a very large rounded head, a compact torso, short limbs, and a cheerful expression. She faces mostly forward with her body slightly angled. Her eyes look toward the viewer. She has pale skin, large golden-yellow irises with bright highlights, dark upper eyelashes, softly curved eyebrows, pink blush on both cheeks, and a tiny gently curved mouth. One hand is loosely curled near her chest on the left side of the image, and the other arm extends slightly outward on the right. Her legs form a light stepping pose, with the forward boot pointing diagonally down toward the left and the other leg bent behind it.",
      "bbox": [-464, -320, 434, 408]
    ,

      "label": "object",
      "caption": "Thick pale cream-blonde hair with softly rounded bangs and curved locks framing both cheeks. A prominent tall cowlick rises from the top of her head and bends forward into a loose hook. Small curled tufts project from either side near the temples. The lower hair forms loose gathered sections beside the shoulders and long flowing locks behind her, with faint peach-pink tones near the ends. Keep the eyes fully visible beneath the bangs.",
      "bbox": [-470, -320, 302, 408]
    ,

      "label": "object",
      "caption": "Two oval brown hair ornaments sit symmetrically near the upper sides of her head. Each has a dark brown lower section and a lighter beige upper section. Two small gold angular hair clips sit above the eye on the left side of the image.",
      "bbox": [-318, -240, -136, 300]
    ,

      "label": "object",
      "caption": "A white fantasy uniform with navy-blue panels and pale blue trim. The upper body has a small high collar, a pale lavender neck ornament, and a red cord decoration tied across the center of the chest with two short hanging ends. Small dark shoulder sections contrast with white sleeves and softly flared cuffs. The front of the outfit has a narrow vertical fastening. Several pointed white skirt panels overlap around the hips, revealing a short dark inner layer underneath.",
      "bbox": [38, -160, 286, 192]
    ,

      "label": "object",
      "caption": "White fitted legwear with pale blue borders and small pink decorative markings near the upper edge. Small white ankle boots have blue-gray soles, pale blue seams, and tiny decorative motifs. The forward boot is fully visible, while the other boot is partly behind the bent leg. Keep the two legs and feet clearly separated.",
      "bbox": [238, -76, 434, 90]
    ,

      "label": "object",
      "caption": "An irregular oval platform made of blue-gray paving stones. The top consists of rounded, uneven stone slabs separated by dark joints. Its thick outer edge follows the shapes of the individual stones, creating a scalloped outline. The character, blue bin, and stacked boxes all rest on this platform.",
      "bbox": [342, -388, 540, 338]
    ,

      "label": "object",
      "caption": "A tall blue rectangular bin behind the character on the left side of the platform. It has a slightly tapered body, a broad fitted lid, angular raised edges, and simple recessed rectangular details. The lower part stands clearly on the paving stones, while a few strands of the character's hair overlap its upper-right side.",
      "bbox": [164, -296, 392, -146]
    ,

      "label": "object",
      "caption": "Two small brown cardboard boxes stacked behind the character on the right. The lower box is broader and has clearly folded corners. The upper box is slightly offset, with visible flap edges and a narrow dark gap between the two boxes. Some long strands of pale hair overlap the stack.",
      "bbox": [216, 108, 382, 296]
    ,

      "label": "object",
      "caption": "Several small golden-yellow butterfly-shaped decorations float around the character's head. Each consists of four soft rounded lobes with a warm brown border. Place a pair above the left side of her head, two near the far-left edge beside her hair, and several on the right side. Vary their sizes and keep them separate from the hair ornaments.",
      "bbox": [-462, -406, -16, 434]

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
  "seed": 826975617498953,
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
