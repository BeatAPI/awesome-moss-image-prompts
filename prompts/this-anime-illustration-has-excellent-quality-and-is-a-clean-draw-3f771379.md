# Dynamic anime battle in radiant light

[Gallery](https://beatapi.io/prompts/moss-image/this-anime-illustration-has-excellent-quality-and-is-a-clean-draw-3f771379) · [Source](https://civitai.com/images/146151625)

![Dynamic anime battle in radiant light](https://media.beatapi.io/prompt-gallery/moss-image/a5a394fb1d08529c/image.webp)

## Prompt

~~~~text
This anime illustration has excellent quality, and is a clean drawing hand-drawn by a human. year 2025, Exceptional quality that stands out as a truly outstanding illustration. masterpiece, best quality, good quality, highres, absurdres, @hatokatu1,
  "summary":
    "meta": [],
    "canvas": "single",
    "caption": "Hakurei Reimu and Kirisame Marisa from Touhou Project are fighting in the middle of a ferocious aerial spell card battle above Gensokyo at night. Exactly two characters are present. The scene captures a split-second of extreme danger: Marisa, the boss, has unleashed her enormous Master Spark directly toward Reimu, while Reimu twists her flying body to narrowly evade the devastating beam and simultaneously counterattacks with spiritual projectiles. The viewpoint is positioned below and slightly behind Reimu, looking diagonally upward toward Marisa. Reimu occupies the lower-left foreground and appears larger because she is closer to the viewer. Marisa flies in the upper-right distance, facing Reimu. The massive Master Spark travels diagonally downward from Marisa's mini-Hakkero toward the lower-left foreground, passing extremely close to Reimu and continuing beyond the bottom of the frame. The two characters are connected by opposing attacks, their gazes, and the movement of the battle. Brilliantly colored danmaku projectiles sweep through the space between them in intersecting spirals, staggered waves, and sharply curving trajectories. Reimu's spiritual bullets collide with Marisa's approaching projectiles, producing scattered magical sparks and fragments. The characters are caught in rapid, graceful aerial motion, with their hair, sleeves, ribbons, and skirts streaming in different directions under the force of the magical attacks. The immense magical beam, dense projectile formations, near misses, and sudden evasive movements create an intense sense of danger and momentum. Despite the overwhelming violence of the confrontation, their movements retain the fluid elegance of an airborne dance. The night sky, moon, clouds, and distant landscape emphasize the tremendous altitude and scale of the battle. No interface elements or written text."
  ,
  "items": [
      "label": "object",
      "caption": "Kirisame Marisa, the airborne boss, positioned high in the upper-right portion of the scene. A young blonde witch with golden eyes, long flowing golden hair, a side braid, and a large black pointed witch hat decorated with a prominent white bow and white frills. She wears a black dress with white frilled edges, a white apron, a white blouse with puffed sleeves, and black shoes. Her posture is forceful and energetic rather than stationary. Her torso twists toward Reimu, one leg is bent behind her, and her other leg extends outward as she moves through the air. She leans forward while thrusting her mini-Hakkero toward Reimu, actively firing Master Spark. Her other arm extends backward for balance. Her hat, blonde hair, skirt, and apron are violently swept backward by the magical recoil. She looks directly toward Reimu with a fearless, excited smile, enjoying the intensity of the battle. Her face and spellcasting pose remain clearly visible.",
      "bbox": [-655, 95, -170, 485]
    ,
      "label": "object",
      "caption": "Hakurei Reimu occupies the lower-left foreground. She is a young shrine maiden with long dark brown hair, brown eyes, and a large red hair ribbon decorated with white frills. She wears her recognizable red-and-white shrine maiden outfit, including a flowing red dress with white frilled trim, a white collar, long detached white sleeves with red markings, a yellow necktie, white socks, and dark shoes. She is actively flying at tremendous speed and executing an abrupt evasive maneuver to escape Marisa's Master Spark. Her torso twists sharply to the side while her lower body continues moving forward. One knee is drawn upward and her other leg stretches backward. Her red skirt flares outward in a broad sweeping arc, while her detached sleeves and long hair whip through the air. Her body is viewed diagonally from behind and below, with her face clearly visible in a three-quarter side view. She looks upward toward Marisa with a fiercely determined expression. Despite the evasive maneuver, she extends one arm toward Marisa and continues firing spiritual projectiles. The powerful beam passes immediately beside her extended sleeve and body. Her pose conveys an instantaneous change of direction, extreme aerial agility, and unwavering concentration.",
      "bbox": [190, -480, 735, 15]
    ,
      "label": "object",
      "caption": "Marisa's mini-Hakkero, a small octagonal magical furnace held in her outstretched hand. It has dark metallic surfaces, golden geometric markings, and a brilliant central opening. The furnace is aimed diagonally downward and leftward toward Reimu. Extremely concentrated magical energy erupts from its central opening. The origin of Master Spark is visibly and physically connected to the mini-Hakkero.",
      "bbox": [-375, 215, -270, 334]
    ,
      "label": "object",
      "caption": "Master Spark, Marisa's legendary colossal magical laser attack. A single enormous continuous beam erupts directly from her mini-Hakkero in the upper-right area and cuts diagonally downward toward the lower-left foreground. The direction is clearly diagonal, not vertical. The beam has an overwhelmingly bright white core surrounded by concentrated golden-yellow energy, brilliant yellow-white rays, and narrow rainbow-colored fringes. Its intense magical energy streams violently along its length, scattering sparks and glowing particles. The main beam maintains a clearly defined continuous shape while its edges surge outward into turbulent streams of energy. It passes within a very short distance of Reimu, narrowly missing her body and brushing past the flowing edge of her detached sleeve. Reimu's face and torso remain visible beside the beam. T
~~~~

## Negative prompt

~~~~text
This anime illustration is unnatural and strange, and is an ugly and subpar illustration. worst quality, worst aesthetic, bad quality, lowres, bad anatomy, artistic error, bad:1.2, off-topic, multiple views, comic, extra digits, fewer digits, fewer, error, missing, jpeg artifacts, artist name, signature, twitter username, username, logo, watermark, scan, unfinished, variations, bad hands,
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 832,
  "height": 1216,
  "seed": 102592728,
  "steps": 50,
  "sampler_name": "er_sde",
  "cfg": 5,
  "generation_width": 832,
  "generation_height": 1216,
  "variant": "SFT"
}
~~~~

LoRA: `ハトカツ屋(hatokatu1) Style for Moss Image / LoKr Moss v1 (weight 1)`
