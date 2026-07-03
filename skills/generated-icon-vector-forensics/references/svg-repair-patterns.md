# SVG Repair Patterns

Use this reference before manual SVG edits.

## Repair Ladder

1. Regenerate when the icon metaphor, style, perspective, or source silhouette is wrong.
2. Rerun preprocessing when the source is good but trace output has halos, seams, color drift, or speckles.
3. Rebuild simple accent shapes as primitives: `rect`, `circle`, `ellipse`, or stroked `path`.
4. Keep the traced large silhouette and repair only the local path segment that creates the artifact.
5. Use masks or same-color foreground overpaint for overlap antialiasing. Avoid background-colored patches for transparent icons.

## Common Fixes

### Small Repeated Shapes

For calendar cells, dots, tabs, sliders, and knobs, replace wobbly traced blobs with primitives:

```xml
<rect x="136" y="215" width="42" height="39" rx="7" fill="#2dd4bf" />
<circle cx="344" cy="350" r="74.5" fill="#f97316" />
```

Keep dimensions stable across repeated items unless the reference intentionally varies.

### Foreground Over Dark Underlay

When a bright foreground shape crosses a dark traced body, antialiasing can look like black dents or outlines. Add a same-color stroke or slightly widen the foreground primitive:

```xml
<rect x="144" y="85" width="38" height="71" rx="18.5"
      fill="#2dd4bf" stroke="#2dd4bf" stroke-width="4" />
```

This is safer than adding a background-colored patch because it remains transparent-background friendly.

### Tiny Dots, Bumps, And Holes In A Fold

Find the smallest path segment that creates the bump. Replace micro-curves with a direct line or one simple curve while preserving the surrounding endpoints:

```xml
<!-- before: many tiny commands around one visible bump -->
L51,200 L45.388,191.582 Q45,191 45,190.3 ... L36.8,180.85

<!-- after: same region, no micro-bump -->
L51,200 L36.8,180.85
```

Rerender immediately. This can fix the artifact without redrawing the whole silhouette.

### Lost Gap Between Badge And Body

Do not enlarge a badge or redraw the panel to hide seams if the reference has a visible transparent gap. Keep badge `cx/cy/r` close to the reference and repair only the body edge underneath.

### Over-Rounded Or Convex Structural Edges

If spline tracing adds a bulge to a large frame, try a hybrid structural trace in the pipeline first. If manual repair is needed, alter only the offending segment; do not replace the whole frame with a new geometric body unless the user accepts design drift.

## Validation

After a manual repair:

- synchronize `raw/` and `optimized/` when they are expected to match;
- render a fresh comparison screenshot;
- crop the repaired area;
- run the pack validator;
- check file size and color count;
- inspect that no unrelated shape moved.
