# Contribute a MOSS-Image example

Include the original creator post URL, a complete prompt, its matching image, and explicit evidence that MOSS-Image made the result. Prompts in the same creator's thread or embedded original-image ComfyUI metadata are accepted when the mapping can be checked. Retain known Base/SFT, LoRA and sampling details; leave missing settings unspecified.

Do not submit promptless showcases, reconstructed prompts described as originals, mixed-model images without identifying the MOSS output, reposts, duplicate prompt variants, or private material. Include applicable licenses or permission when available; do not infer commercial permission from a public post.

Edit `sources/verified.json`, run `python3 scripts/build.py`, then `python3 scripts/build.py --check`. Generated entries include creator attribution and separate image and prompt source URLs when needed. The website is synchronized from the same approved catalog.
