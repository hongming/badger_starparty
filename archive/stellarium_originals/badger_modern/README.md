# badger_modern — 飞獾 + 现代星座（无麒麟座）

This sky culture combines Stellarium's Modern sky culture with the Badger asterism:

- 87 modern constellations (all except Monoceros)
- 1 Badger constellation (`CON badger_modern Bad`)
- 88 constellations total, 91 modern asterisms
- Monoceros constellation entry removed, plus 19 Monoceros boundary edges

## Files

- `index.json` — 88 constellations, modern lines/names/art, Badger entry
- `description.md` — sky culture description
- `illustrations/` — modern artwork (from Stellarium) + `badger.png`

## Install

```bash
mkdir -p "$HOME/Library/Application Support/Stellarium/skycultures/badger_modern"
cp -R badger_modern/. "$HOME/Library/Application Support/Stellarium/skycultures/badger_modern/"
```

Then restart Stellarium, open **F4 → Sky Culture**, select **“飞獾与现代星座（无麒麟座）”**, and enable **Constellations** and **Constellation Art**.

## Notes

- The Badger label is `飞獾` (`common_name.english` and `native`), so it shows in the translated label style.
- Constellation line color is a global Stellarium setting; currently set to gold (`const_lines_color = 1.0,0.75,0.35`).
- Monoceros is intentionally absent; the Badger occupies its place.

## Sources / licenses

- Modern constellations, names, lines, and artwork: Stellarium Modern sky culture, CC BY-SA 4.0.
- Badger text, lines, and illustration: Night Whisper Star Party, CC BY 4.0. The badger illustration is adapted from the DBCLS Japanese badger illustration (CC BY 4.0).
