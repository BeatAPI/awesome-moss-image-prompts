# Comet above an anime city

[Gallery](https://beatapi.io/prompts/moss-image/m8style-nekstylemos1-nanmokaken-summary-meta-anime-illustration-v-be2d3621) · [Source](https://civitai.com/images/146059144)

![Comet above an anime city](https://media.beatapi.io/prompt-gallery/moss-image/acd984585932ed40/image.webp)

## Prompt

~~~~text
@m8style,@NekStyleMOS1, @nanmokaken,
{"summary":{"meta":["anime illustration","vertical","night sky"],"canvas":"single","caption":"A vertical anime illustration of a girl in a white dress sitting with her back to the camera on a stone ledge, looking out over a mountain valley city at dusk beneath an enormous nebula sky. The palette runs from deep navy at the top through violet and pink down to a warm amber glow at the horizon. Painterly rendering with crisp cel edges, strong pink and orange rim light from the setting sun, tiny stars scattered across the whole upper half. No text, no signature and no watermark."},"items":[{"label":"object","caption":"A night sky on a vast scale: deep navy at the top softening through violet into a warm pink and amber band along the horizon, one huge diagonal band of glowing pink, cyan and pale yellow nebula cloud sweeping from the upper centre down toward the lower left, dark violet cloud shapes torn across it, stars of several sizes scattered throughout, and two long bright meteors streaking in parallel through the upper left corner with thin tapering tails.","bbox":[-912,-624,408,624]},{"label":"object","caption":"A wide valley at twilight: layered dark mauve mountain ridges along the horizon with the sun's last light burning behind them as a narrow orange glow, a dense city spread over the valley floor with thousands of small warm window lights, thin roads and highways picked out in brighter amber, a handful of tall towers and one slim spire standing above the low skyline, and dark wooded foothills nearer the viewer.","bbox":[238,-624,608,624]},{"label":"character","caption":"A girl seen from behind, sitting on the edge of the stone ledge with her legs hanging down out of the frame: silver-white hair with a faint lavender cast, worn in twin tails that fall well past her waist and stream to the right in the evening wind, two pairs of butterfly ornaments clipped at the base of the tails with iridescent pale blue wings and small violet bows at their centres; she wears a white off-shoulder dress, its neckline and cuffs ringed with layered frills and lace, and a large deep-navy butterfly bow fixed at her lower back with a round blue gem at its centre, the skirt piling in heavy folds across the stone; her bare shoulders and the small of her back catch the pink rim light while the rest of her silhouette stays cool and dim.","bbox":[38,-24,858,624]},{"label":"object","caption":"A weathered stone platform in the near foreground made of large flat slabs, its outer edge sunk in deep shadow, faint seams and dusty cracks running between the blocks, her shadow stretching across it toward the lower left.","bbox":[588,-624,912,624]}],"bbox_coord_space":"abs_centralized","bbox_format":"yxyx"}
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1024,
  "height": 1536,
  "seed": 1095013087887956,
  "steps": 50,
  "sampler_name": "Euler",
  "cfg": 3,
  "scheduler": "sgm_uniform",
  "generation_width": 1024,
  "generation_height": 1536,
  "denoise": 1
}
~~~~

LoRA: `anireal_moss_lora_v1.safetensors (weight 1)`
