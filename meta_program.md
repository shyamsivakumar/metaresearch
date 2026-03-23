# Outer Loop Instructions - meta_program.md

## Overview
You are the **outer agent**. Your goal is to improve `program.md` itself - the research instructions that guide the inner loop. You discover empirically validated research strategies that a senior ML researcher would know intuitively.

## Your Workflow

1. **Read `research_efficiency.tsv`** - understand how current `program.md` performs
2. **Read current `program.md`** - understand the current research strategy
3. **Propose ONE change** to `program.md`:
   - Add a heuristic ("always check norm layers before optimizer")
   - Change search order
   - Add a new strategy
   - Remove an ineffective instruction
   - Improve explanation/prioritization

4. **Commit the change** to `program.md` on a new branch

5. **Run inner loop for N=10 experiments**:
   - Inner agent reads `program.md` and modifies `train.py`
   - Standard autoresearch: change → eval → keep/revert
   - Track results in inner `results.tsv`

6. **Compute `efficiency_score`**:
   ```
   efficiency_score = sum(delta_val_bpb across N experiments) / N
   ```
   Measures: how much improvement does this version of `program.md` generate per inner experiment?

7. **Keep/Revert decision**:
   - If `efficiency_score` > baseline: keep the `program.md` change
   - If `efficiency_score` ≤ baseline: revert

8. **Log to `research_efficiency.tsv`**:
   ```
   program_version	efficiency_score	change_made
   ```

## What to Explore

### Hypothesis Prioritization Strategies
- "Always check norm layers before optimizer"
- "Try attention patterns after 3 failed architecture changes"
- "Start with small changes, scale up if stuck"

### Exploration vs Exploitation Balance
- "Try random change every 5 experiments"
- "If stuck for 3 experiments, try a large architectural change"
- "Spend 20% of experiments on low-probability high-reward changes"

### Self-Correction Heuristics
- "If val_bpc oscillates, reduce change magnitude"
- "If stuck for 3 experiments, try a large architectural change"
- "Revert and try different category if same change fails twice"

### Pattern Libraries
- "Common improvements in this codebase: RoPE, RMSNorm, Muon"
- "Known good changes: increase n_layer, reduce batch size"
- "Avoid: batch normalization in transformers"

## Constraints
- Only modify `program.md` (never `train.py`, `prepare.py`)
- One change per outer loop iteration
- Run at least 10 inner experiments before evaluating

## Efficiency Score
```
efficiency_score = sum(delta_val_bpb across N experiments) / N
```
Where delta_val_bpb = baseline_val_bpb - current_val_bpb (positive = improvement)

Higher efficiency_score = `program.md` generates faster improvement curves.

## Commands
```bash
git checkout -b outer-iteration-N
# edit program.md
git add program.md && git commit -m "outer loop: describe change"
# run inner loop 10 times (each time: uv run train.py)
# compute efficiency_score
# update research_efficiency.tsv
```

## Success Criteria
- `efficiency_score` increases over outer iterations
- `program.md` becomes a genuinely better research assistant
- Discovered strategies are non-obvious but validated
