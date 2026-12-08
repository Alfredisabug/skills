---
name: alfred-web-asset-workflow
description: Alfred's personal asset-first workflow for building or redesigning a web page that needs newly generated images (hero banner, feature illustrations, backgrounds). Enforces three human-approval gates - plan style & asset list -> generate and approve images one by one -> only then write or modify page code. Manual invocation only.
disable-model-invocation: true
---

# Alfred Web Asset Workflow

Asset-first, human-in-the-loop workflow: **no phase may start until the user explicitly approves the previous gate** (any clear approval such as "confirm", "approved", "OK", "確認", "通過"). Silence or ambiguous replies are not approval.

For visual direction (palette, typography, layout taste), apply the `frontend-design` skill instead of improvising.

---

## Phase 1: Detect Context, Define Style, Plan Assets

1. **Resolve file paths (Facts first)**
   - **Existing page**: scan the working directory; reuse the project's existing image folder and target HTML/front-end files.
   - **New page, no path given**: propose defaults (e.g. `./images/`, `./index.html`) in the plan and let the user confirm.
2. **Define Design Tokens**: primary/secondary colors (hex), lighting & texture, composition style. For an existing page, derive them from its current CSS and imagery.
3. **Asset Plan table**: every image to add or replace, each with:
   - Filename (lowercase kebab-case, e.g. `hero-banner.png`)
   - Target page section (new section or replaced image)
   - Aspect ratio (`16:9`, `1:1`, `4:3`, ...)
   - Image-generation prompt (English)
4. **GATE 1 — stop and ask**:
   > "Above are the detected (or proposed) paths, visual style, and asset list. Confirm to start generating images one by one, or tell me what to adjust."

---

## Phase 2: Generate & Approve Images (one at a time)

1. Generate **exactly one image** per turn:
   - Use the environment's native image-generation tool, or a mounted image-generation MCP tool, with the prompt approved in Phase 1.
   - If no image-generation capability is available, **stop immediately** and tell the user. Never substitute SVG code, placeholder images, or stock/online URLs.
   - Save the image directly into the confirmed local folder. Overwrite an existing image only if the user agreed in Phase 1; otherwise use a new filename.
2. Report: full saved file path, the exact prompt used, and actual image dimensions.
3. **GATE 2 — stop and wait**:
   > "Image X/N saved to `<path>`. Does it meet expectations? Reply 'approved' to continue, describe changes (e.g. darker background, different composition), or reply 'approve all remaining' to generate the rest in one go and review them together."
4. **Batch opt-in**: only when the user explicitly says so (e.g. "approve all remaining"), generate all remaining images, then report every path/prompt/size and wait for one combined approval. Revisions after a batch return to one-at-a-time.
5. Proceed to Phase 3 only when **every** image in the plan is approved.

---

## Phase 3: Write or Update Page Code

1. Start coding only after all assets are approved.
2. **Image references**: `<img>` and CSS `background-image` must use correct paths **relative to the page file** pointing at the generated local images. Never use online placeholder/stock URLs (Unsplash, placeholder.com, etc.).
3. **Consistency**
   - New page: CSS colors must match the Phase 1 Design Tokens and the actual image tones.
   - Existing page: preserve layout structure and functional logic; change only the specified sections and styles.
4. **Delivery report**: list all added/modified files, and give a local preview method that fits the project (prefer the project's existing start script if one exists).
