# Orchestration And Subagents

Use this reference when the icon-pack run is large enough for `codex-dynamic-workflows`, multiple preview packs, or subagent-assisted review.

## Workflow Artifact

Create a run directory in the target project when the work has multiple packs, many icons, or explicit subagent use:

```text
.workflow/generated-icon-pack-<slug>/
|-- plan.md
|-- state.json
|-- orchestration.md
|-- packets/
|-- results/
`-- final-report.md
```

The artifact records:

- icon contract;
- preview prompt set;
- generated preview paths;
- user selection;
- vectorization settings;
- repair log;
- visual QA crops;
- validation evidence.

## Stage A Packets: Preview Selection

Use independent packets where possible:

```text
Packet ID: prompt-directions
Objective: draft 3-5 distinct vector-friendly pack prompts from the same icon contract.
Expected output: prompt list with palette, geometry, avoid list, and selection rationale.
```

```text
Packet ID: preview-board
Objective: assemble generated preview sheets into a labeled board for user selection.
Expected output: board path plus a short neutral comparison of candidates.
```

Stop after preview-board until the user selects a pack. Do not vectorize all candidates unless the user explicitly asks.

## Stage B Packets: Production

After selection, split only disjoint work:

```text
Packet ID: vectorization
Objective: slice, normalize, vectorize, optimize, and validate the selected pack.
Ownership: pipeline commands and generated output directories.
```

```text
Packet ID: visual-qa
Objective: render comparison boards and mark defects without editing SVGs.
Ownership: screenshots, crops, QA notes.
```

```text
Packet ID: svg-repair
Objective: repair specific SVG defects listed by visual QA.
Ownership: only the named SVG files and synchronized raw/optimized copies.
```

```text
Packet ID: final-verification
Objective: rerender, crop repaired regions, run validation, and compare against user criteria.
Ownership: verification notes and final report.
```

## Subagent Rules

When a subagent runner is available:

- delegate prompt-direction exploration, preview-board assembly, visual QA, and final verification;
- keep user blocking decisions and final SVG integration in the main agent;
- assign non-overlapping output folders or files;
- require each worker to report exact paths and verification commands;
- do not let multiple workers edit the same SVG.

When no subagent runner is available:

- simulate the same packets as isolated passes;
- write notes under `.workflow/.../results/`;
- integrate only after packet notes are complete.

## Approval Gate

Ask for user selection after Stage A with a concise choice request:

```text
I generated these preview packs: A, B, C. Pick one pack to continue, or name traits to combine. I will only vectorize and repair the chosen direction.
```

Proceed to Stage B only after that selection.
