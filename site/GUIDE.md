# Poker editorial maintenance

The Pages site keeps its current researched content within the original green felt visual design, restored on 2026-12-03. It explains the design behind the deployed App. `site/RESEARCH.md` is its claim ledger; read it before changing technical prose. `site/DESIGN.md` records the composition.

## Sources and rendering

- `site/index.html` owns all editorial content and the existing in-place language switch. Edit both `<span lang="en">` and `<span lang="zh">` copies, including captions and source labels.
- `site/style.css` is the original felt design from `e4b9471`; `site/landing.css` adds only layout for the current researched chapters. Preserve the radial green background, thin system sans headings, centered hero, white/dark pill actions and rounded table image.
- `site/landing.py` copies the editorial stylesheet and hashes stylesheet/script references. It no longer manufactures a grouped landing from `landing.json`.
- `scripts/build-site.sh` assembles `_site` without an App build or environment reads. It no longer extracts sample cards or serves a sample-hand widget.
- Keep canonical/social metadata, App URL, signature and shared project footer intact.
- Preserve #streets, #use and #start. They now point directly to editorial sections, without hidden disclosures.

## Refreshing evidence

The only main App visual is `docs/images/practice-current.png`, an existing authentic Local Practice capture at 1468×1247. Refresh it when the visible table changes. Use a guest identity, key-free Local Practice and settled animations; never capture keys, private prompts or saved personal history. Existing gameplay GIFs, lobby/preview stills and venue art remain repository assets, but are not editorial chapters.

The information boundary belongs to `services/pokerVariables.ts`; requests/parsing to `services/aiProviders.ts`; sampling/style and fallbacks to `services/pokerAi.ts`; chip movement to `services/pokerEngine.ts`; preview to `services/promptPreview.ts`; key-free rules to `services/localPractice.ts`. Do not infer stronger guarantees than those implementations establish. Do not change variables, prompts, plugins or algorithms to make page prose true.

## Check

```sh
bash scripts/build-site.sh
python3 -m http.server 8362 --directory _site --bind 127.0.0.1
```

Verify 1440, 390 and 320px in both languages, system dark and reduced motion, source links, image loading, focus visibility and old anchors. All new copy must switch. Confirm one main App image and no game controls or GIF playback. Review changes locally; publication remains a separate action.
