# Art folder

Drop the finished files here, keeping the paths from `manifest.csv`.

```
art/
  manifest.csv          <- the list of every asset the game expects
  bg/                   <- backgrounds, 1920x1080
  sprites/<girl>/       <- transparent PNG, 1000-1400 px tall
  cg/                   <- base-build CG, 1920x1080
  cg/explicit/          <- paid-build CG only
  overlays/             <- transparent layers (runes)
```

If a file is missing, the game draws a coloured placeholder instead and keeps
running. In a developer build the placeholder also shows the asset name.

The full guide is in `docs/art-guide.md`.
