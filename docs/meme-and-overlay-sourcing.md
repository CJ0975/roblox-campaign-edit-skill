# Meme, reaction, and picture-overlay sourcing

The visual style requires real relevant pictures/GIFs/PNGs, not emoji substitutes. Emojis may be used only when the user explicitly requests emoji graphics.

## Search process

1. Search by the exact emotion or reaction plus the required format:
   - `confused monkey puppet reaction transparent PNG`
   - `SpongeBob disappointed reaction transparent GIF`
   - `shouting man reaction transparent PNG`
   - `shocked Pikachu transparent PNG`
   - `Discord official brand assets`
2. Use the image-search tool to discover candidates, then open the original source page with web search/fetch tools.
3. Inspect the original asset, not only the search thumbnail.
4. Prefer transparent PNGs or short GIFs with a recognizable pose, no watermark, no unrelated text, and a crop that works in the safe zone.
5. Download the original or highest-quality permitted file. Do not screenshot a search result.
6. Record source URL, page title, asset filename, license/usage note, and intended event in `asset-research-log.csv` and `asset-provenance.json`.
7. Test the asset over the actual gameplay crop. Reject it if it is generic, tiny, blurry, visually unrelated, or covers the action.

## Preferred discovery sources

Use user-provided assets first. For discovery, common sources include:

- Know Your Meme for identifying the exact meme/reaction and context;
- Tenor or GIPHY for short reaction GIFs;
- PNG image repositories for transparent stills, after checking the original page and usage terms;
- official brand asset pages or Brandfetch for Discord/platform branding;
- image-search results only as a discovery index, never as provenance by themselves.

The agent must check rights/usage requirements and follow the user’s licensing requirements. If a source is unclear, ask the user or use a licensed/user-provided alternative.

## Visual matching rules

- Match the visual to the narration and event: confusion for a miss, shouting for a harsh fail, shock for a final payoff, success/check for a win.
- Do not use a random reaction because it is easy to find.
- Do not use emoji faces in place of the requested meme picture.
- Do not generate a fake reaction card when the brief asks for a real picture/GIF.
- Do not place a reaction over the tracked arrow/circle or the gameplay evidence.
- Keep visual popups short and aligned to their SFX.
