---
name: generated-icon-vector-forensics
description: Generate and repair custom AI-made icon packs through two-stage preview selection, raster sheet generation, slicing, vectorization, visual forensics, subagent-assisted QA, and local SVG cleanup. Use when replacing emoji, Lucide, stock icons, or generic icon systems with generated icons; when the user should choose among several AI-generated icon-pack previews before final vectorization; when vectorized SVG icons have halos, color seams, dents, holes, bulges, lost gaps, over-smoothing, jagged edges, wrong shape scale, or trace artifacts; or when another icon-pack skill needs dynamic workflow orchestration, manual QA, and repair after automated vectorization.
---

# Generated Icon Vector Forensics

Use this skill to turn AI-generated raster icon sheets into inspectable, clean SVG icon packs without losing the generated reference's character. The leading word is **forensics**: preserve the reference, identify the exact visual defect, and fix only the smallest SVG region that caused it.

## Load First

- If raster generation is needed, read `imagegen`.
- For multi-pack preview generation, parallel QA, or delegated inspection, read `codex-dynamic-workflows`.
- If the pack pipeline scripts are available, read `generated-icon-pack`.
- For direct SVG edits, read `moai-tool-svg`.
- For SVG size and delivery review, read `svg-optimization` and `svg-inline` when available.
- For repeated visual regressions, read `systematic-debugging`.
- Before saying the pack is fixed, read `verification-before-completion`.

Completion criterion: every relevant supporting skill has either been read or explicitly ruled unavailable before tool work begins.

## Two-Stage Workflow

Work in two stages by default unless the user explicitly provides a chosen source image or asks for direct cleanup.

### Stage A: Preview Packs

1. Create or update a workflow artifact using `codex-dynamic-workflows` when the task has multiple icons, multiple styles, or any subagent/parallel review request.
2. Generate several distinct preview sheets or mini-packs with `$imagegen`. Use separate prompts for distinct visual directions; do not rely on `n` for different concepts.
3. Keep previews raster-first. Do not spend time on full vector repair before the user chooses a direction.
4. Build a preview board showing every candidate pack with labels such as `preview A`, `preview B`, and `preview C`.
5. Stop and ask the user to choose the preferred pack or direction.

Completion criterion: the user has selected one preview pack or explicitly approved a merge of specific traits from multiple previews.

### Stage B: Chosen Pack Production

1. Continue only from the selected preview pack.
2. Slice, normalize, vectorize, optimize, inspect, and repair the chosen pack.
3. Use subagents or simulated packet passes for independent visual QA, SVG repair suggestions, integration review, and final verification when the current environment allows or when the task is large enough to benefit.
4. Integrate packet results explicitly; the main agent owns the final SVG files and final judgment.

Completion criterion: only the chosen pack is promoted to final SVG output, and rejected previews remain archived as candidates, not as deliverables.

## Production Workflow

1. **Define the icon contract.**
   Write a compact contract before generation: icon names, semantic slugs, target viewBox, palette, background/removal strategy, fill/stroke style, perspective, corner language, number of preview packs, selection criteria, forbidden generic icon sources, and output path.

   Completion criterion: the contract is specific enough that a new sheet can be judged as matching or failing before vectorization.

2. **Generate vector-friendly raster previews.**
   Use `$imagegen` for strict grid sheets with isolated icons, equal gutters, no labels, flat color, limited palette, no shadows, no textures, and no watermark. Keep the original sheets and every normalized PNG for later comparison.

   Completion criterion: every preview pack contains every requested icon once, centered in its cell, and recognizable before selection.

3. **Pause for selection.**
   Present preview board paths and ask the user to choose the pack or direction before final vectorization.

   Completion criterion: the user chooses the source pack; no full repair begins before that choice.

4. **Slice, normalize, and vectorize conservatively.**
   Prefer the `generated-icon-pack` scripts when present. Start with palette snapping, hard alpha, minimum component removal, `hierarchical cutout`, spline tracing, structural-color hybrid tracing, and simple-shape regularization for accent colors.

   Completion criterion: raw SVGs, optimized SVGs, normalized PNGs, a manifest, and a validation report can all be traced back to the source sheet.

5. **Build a comparison board.**
   Render at least source PNG/reference, old trace, and current clean SVG side by side. Use browser screenshots or an equivalent renderer; crop suspect regions at high zoom instead of judging only the full contact sheet.

   Completion criterion: there is a current comparison screenshot and one or more high-zoom crops for every defect being discussed.

6. **Classify before fixing.**
   Use the repair ladder:
   - concept or style failure: regenerate the raster cell;
   - color halos, seams, or background spill: rerun preprocessing/vectorization options;
   - wobbly small squares, dots, tabs, knobs, or circles: rebuild as SVG primitives;
   - large silhouette dents, folds, or bulges: preserve the trace and edit only the local path segment;
   - antialias darkness where a foreground shape crosses a dark underlay: use same-color overpaint/stroke or a true mask, not a background-colored patch unless the icon is intentionally background-locked.

   Completion criterion: the chosen fix type matches the root cause, and no broader rewrite is planned for a local artifact.

7. **Repair one variable at a time.**
   Keep the generated reference as the anchor. Do not redraw the whole icon when the defect is local. Synchronize `raw/` and `optimized/` copies when manual edits are made unless the project intentionally keeps them different.

   Completion criterion: each iteration has one visual hypothesis, one SVG or pipeline change, and one fresh render.

8. **Inspect manually and iterate.**
   Compare the new render against the reference at normal size and high zoom. Watch for the secondary regressions that often follow cleanup: changed scale, lost gap, softened corners, hard jagged edges, color outlines, cap dents, new holes, or a shape drifting away from the source.

   Completion criterion: every user-reported defect is either visibly gone in the latest crop or documented as still present with the next local hypothesis.

9. **Validate and report.**
   Run SVG validation, compare raw and optimized when expected to match, check file size, and update the comparison screenshot path. Report only the files touched, the verification evidence, and the remaining visual checklist.

   Completion criterion: validation passes, screenshots are current, and the final answer tells the user exactly what to inspect.

## Context Pointers

- Read `references/visual-qa.md` when setting up screenshots, crops, review boards, or a user feedback loop.
- Read `references/orchestration.md` when generating multiple preview packs, using subagents, simulating packet passes, or creating workflow artifacts.
- Read `references/svg-repair-patterns.md` before manual SVG surgery or when automated vectorization keeps producing artifacts.

## Hard Rules

- Preserve reference geometry unless the user explicitly asks to redesign.
- Prefer primitives for simple repeated accent shapes; prefer local path edits for large traced silhouettes.
- Avoid background-colored patches in reusable transparent icons; prefer true path edits, masks, or same-color foreground overpaint.
- Never trust the SVG text alone for visual quality. Render and inspect.
- Do not claim an artifact is fixed without a fresh render and validation output.
