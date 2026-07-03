# Generated Icon Vector Forensics Skill

A Codex skill for generating custom icon packs without default-looking emoji or generic icon libraries. The workflow generates several raster preview packs first, waits for the user to choose a direction, then vectorizes and repairs only the chosen pack.

## What It Does

- Generates multiple icon-pack preview sheets with `$imagegen`.
- Uses a two-stage approval flow: preview selection first, SVG production second.
- Orchestrates larger runs with `$codex-dynamic-workflows` and subagents or simulated work packets.
- Slices, normalizes, vectorizes, optimizes, renders, inspects, and repairs selected icons.
- Handles common AI-vectorization defects: halos, seams, dents, holes, bulges, lost gaps, over-smoothing, jagged edges, and shape drift.
- Keeps the generated reference as the visual oracle instead of redrawing the whole icon pack from scratch.

## Repository Layout

```text
.
|-- README.md
|-- LICENSE
|-- install.sh
|-- scripts/
|   `-- validate_skill.py
`-- skills/
    `-- generated-icon-vector-forensics/
        |-- SKILL.md
        |-- agents/
        |   `-- openai.yaml
        `-- references/
            |-- orchestration.md
            |-- svg-repair-patterns.md
            `-- visual-qa.md
```

## Install

Run from the repository root:

```bash
./install.sh
```

By default this installs to:

```text
${CODEX_HOME:-$HOME/.codex}/skills/generated-icon-vector-forensics
```

If the skill already exists, the installer exits without overwriting it. To replace an existing local copy:

```bash
UPDATE=1 ./install.sh
```

Restart Codex after installing so the skill list refreshes.

Manual install:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/generated-icon-vector-forensics "${CODEX_HOME:-$HOME/.codex}/skills/"
```

## Usage

Example prompt:

```text
Use $generated-icon-vector-forensics to create a custom icon pack for dashboard buttons.
Generate three different preview packs first, let me choose one, then vectorize and repair the selected pack.
```

The skill is designed to cooperate with these companion skills when available:

- `imagegen` for raster preview generation.
- `codex-dynamic-workflows` for workflow artifacts, approval gates, subagents, and simulated packets.
- `generated-icon-pack` for existing slicing/vectorization pipeline scripts.
- `moai-tool-svg` for direct SVG repair.
- `svg-optimization` and `svg-inline` for delivery checks.
- `systematic-debugging` and `verification-before-completion` for repeated visual regressions and final evidence.

If a companion skill is unavailable in the current Codex environment, the agent should explicitly rule it unavailable and continue with the best local fallback.

## Validate

Local standalone validation:

```bash
python3 scripts/validate_skill.py
```

If Codex's `skill-creator` system skill is installed, you can also run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" \
  skills/generated-icon-vector-forensics
```

## License

MIT. See [LICENSE](LICENSE).
