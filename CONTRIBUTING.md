# Contribute a MOSS-Image example

Include the original creator post URL, a complete prompt, its matching image, and explicit evidence that MOSS-Image made the result. Prompts in the same creator's thread, embedded original-image ComfyUI metadata, and public Civitai or Hugging Face generation metadata are accepted when the mapping can be checked. Include every required reference image; exclude cases whose reference inputs are missing. Retain known Base/SFT, LoRA and sampling details; leave missing settings unspecified.

Do not submit promptless showcases, reconstructed prompts described as originals, mixed-model images without identifying the MOSS output, reposts, duplicate prompt variants, or private material. Include applicable licenses or permission when available; do not infer commercial permission from a public post.

Edit `sources/verified.json`, run `python3 scripts/build.py`, then `python3 scripts/build.py --check`. Choose the primary use case: design, product, portrait, nature, architecture, illustration or creative. Text and JSON are independent prompt formats. Generated pages show a concise Source link; the catalog retains creator attribution and separate image and prompt URLs when needed. The website is synchronized from the same approved catalog.
