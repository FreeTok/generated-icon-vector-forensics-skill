# Visual QA Loop

Use this reference when generated icon cleanup depends on manual inspection.

## Comparison Board

Render the same icon in adjacent panels:

- generated or normalized PNG reference;
- old automated trace;
- current clean SVG;
- optional previous clean attempt when checking regressions.

Use the same rendered dimensions, stage background, and padding for every panel. Label versions by process, not quality, for example `old trace`, `primitive clean`, `local path repair`.

For Stage A preview selection, render whole sheets or representative icons from each candidate pack in one board. Label candidates neutrally as `preview A`, `preview B`, `preview C`; do not call a candidate final before the user chooses it.

## Browser Render

Prefer browser rendering when the icon will ship on the web. A generic command:

```bash
google-chrome --headless=new --no-sandbox --disable-gpu \
  --window-size=900,900 \
  --screenshot=output/compare.png \
  file:///absolute/path/to/render.html
```

If Chrome needs approval or is unavailable, use another renderer and state that the rendering engine changed.

## Crops

Crop suspect regions after every visual fix. Typical regions:

- intersections between overlapping colors;
- top tabs/capsules over dark headers;
- folds, tails, notches, and sharp tips;
- badge edges where a circle overlaps a panel;
- repeated small cells that should have identical geometry.

Use source crops, old trace crops, and current crops when the user says the new version drifted from the reference.

## Review Checklist

At normal size and high zoom, check:

- no halos or chroma-key color residue;
- no isolated specks or tiny holes;
- no unwanted black or accent outlines at color intersections;
- no spline bulges on straight or folded structural edges;
- no over-softened corners when the reference is crisp;
- no jagged staircase edges when the reference is smooth;
- no lost transparent gap between overlapping shapes;
- no changed badge/circle scale unless intended;
- no drift in repeated primitives such as cells, sliders, or tabs.

## User Feedback Loop

When the user marks a defect on a screenshot, treat the screenshot as the current oracle. Reproduce the view locally, crop the exact region, change one thing, rerender, and compare again.

Do not respond with a broad explanation when the user is giving pixel-level feedback. Implement the smallest credible fix, then provide the updated screenshot path and the narrow checklist to inspect.
