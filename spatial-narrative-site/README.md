# Spatial Narrative — Interactive Presentation

A static, GitHub Pages-ready presentation site converted from `Spatial_Narrative_Two_Microteachings_Updated.pptx`.

## Included

- All 25 slides, rendered from the original PowerPoint to optimized WebP images.
- Presenter notes extracted from the PowerPoint notes pages: teacher script, stage directions, possible student responses, and teaching purpose.
- Keyboard navigation, progress bar, slide overview, fullscreen, presenter-notes drawer, and a simple stopwatch.
- Slide 9 embeds the original YouTube source (Ampisound, *Dying Light — Zombie Parkour POV*) instead of redistributing a video file.

## Local preview

Open `index.html` in a modern browser. For the notes JSON to load reliably, it is better to use a local static server:

```bash
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

## Publish to the existing GitHub Pages repository

Copy the entire `spatial-narrative/` folder into the root of your existing repository, without replacing the repository's current `index.html`. Commit and push to the branch used by GitHub Pages. The presentation will be available at the repository's Pages base URL plus `/spatial-narrative/`.

If Pages is configured to deploy from the `main` branch and repository root, no build step is needed.

## Controls

- `←` / `→` or `Space`: previous / next slide
- `Home` / `End`: first / last slide
- `N`: show / hide presenter notes
- `O`: slide overview
- `F`: fullscreen
- `Esc`: close notes or overview

The slide images preserve the original 16:9 PowerPoint design. The website UI is responsive for desktop, tablet, and mobile.
