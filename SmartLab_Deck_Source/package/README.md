# SmartLab Soutenance — Deck Source

This is the full source used to generate `SmartLab_Soutenance.pptx`. Edit `build_deck.js`
and re-run to regenerate the deck with your changes.

## Folder structure

```
build_deck.js       ← main script: all 23 slides, colors, layout, text
gen_icons.js         ← generates the icon PNGs used on cards/callouts
icons/                ← pre-rendered icons (already built — you only need to
                        re-run gen_icons.js if you add/change an icon)
images_flat/          ← your report images (diagrams, screenshots, tech-stack
                        logos), flattened to match the paths build_deck.js expects
```

## One-time setup

```bash
npm install -g pptxgenjs react-icons react react-dom sharp
```

## Regenerate the deck after edits

```bash
export NODE_PATH=$(npm root -g)
node build_deck.js
```

This writes `SmartLab_Soutenance.pptx` next to the script.

## If you add a new icon

1. Open `gen_icons.js`, add an entry to the `icons` object, e.g.
   `my_new_icon: [fa.FaSomeIcon, 'FFFFFF']` (browse available icons at
   https://react-icons.github.io/react-icons/icons/fa6/ — the `fa`, `md`,
   `gi`, `bs`, `io` imports at the top map to different icon packs).
2. Run:
   ```bash
   export NODE_PATH=$(npm root -g)
   node gen_icons.js
   ```
3. Reference it in `build_deck.js` with `ICO('my_new_icon')`.

## Where things live in `build_deck.js`

- **Colors** — top of the file (`NAVY`, `ROYAL`, `STEEL`, `SKY`, `MUTED`, `LIGHT`,
  `RULE`, `DARK`, `BODY`, `WHITE`, `GREEN`, `RED`). Change these to re-theme the
  whole deck at once.
- **Fonts** — `TITLE_FONT` (Cambria) and `BODY_FONT` (Calibri). Stick to the
  PowerPoint-safe list (Arial, Calibri, Cambria, Times New Roman, Courier New,
  Bookman Old Style, Century Schoolbook) so text doesn't overflow in real
  PowerPoint.
- **Each slide** is a `{ ... }` block, in order, with a big comment header like
  `// SLIDE 7 — USE CASE DIAGRAM`. Find the block, edit the text/layout, save,
  re-run.
- **Helper functions** at the bottom (`placeContainImage`, `placeScreenshotPair`,
  `footer`, `sectionTag`, `title`) — used by multiple slides; edit once to
  affect everywhere they're used.

## Common tweaks

- **Reorder slides**: cut/paste the whole `{ ... }` block for a slide to a new
  position in the file. Update the `footer(s, N)` page number at the end of
  each moved block if you care about it matching physical order (cosmetic only).
- **Change slide count for a defense time limit**: delete a slide's `{ ... }`
  block entirely, or comment it out with `/* ... */`.
- **Swap a screenshot**: change the path string inside `IMG('implementations_images/N.png')`
  to a different file in `images_flat/`.
- **Change card/bullet text**: edit the arrays near the top of each slide block
  (e.g. `const cards = [...]`, `const objs = [...]`, `const feats = [...]`).

## After editing — validate before presenting

```bash
python3 /mnt/skills/public/pptx/scripts/office/validate.py SmartLab_Soutenance.pptx
```

(only works inside this sandboxed environment; skip if running locally without
that skill folder — PowerPoint itself will simply tell you if a file is corrupt.)
