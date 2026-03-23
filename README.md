# metaresearch

Outer loop that optimizes `program.md` itself - discovering empirically validated research strategies.

## What it does

Extends Karpathy's autoresearch pattern by adding a nested loop: the same autoresearch mechanism that improves `train.py` now improves the research instructions themselves. `program.md` is the bottleneck no one is optimizing - `metaresearch` fixes that.

## The Insight

`program.md` is a research strategy encoded in prose. Senior ML researchers have intuitions about what to try first, when to switch strategies, and how to escape local optima. `metaresearch` automatically discovers these strategies empirically.

## How It Works

### Nested Loop Structure

**Outer loop** (runs `claude --program meta_program.md`):
1. Proposes one change to `program.md`
2. Runs inner loop for N=10 experiments
3. Computes `efficiency_score`
4. Keeps/reverts based on efficiency improvement

**Inner loop** (runs `claude --program program.md`):
- Standard autoresearch using current `program.md`
- Modifies `train.py` → evaluates → keeps/reverts

### Efficiency Score
```
efficiency_score = sum(delta_val_bpb across N experiments) / N
```

Higher = this version of `program.md` generates faster improvement curves.

## What Gets Discovered

`program.md` that generates faster improvement curves - empirically validated research strategies that a senior ML researcher would know intuitively, extracted automatically.

Examples of discoveries:
- "Always check norm layers before optimizer"
- "Try random change every 5 experiments"
- "If stuck for 3 experiments, try a large architectural change"
- "Common improvements: RoPE, RMSNorm, Muon"

## Novel Output Artifact

**`research_efficiency.tsv`** - Tracks which `program.md` versions generate the best improvement curves. The best version is a discovered research strategy.

## Comparison vs Standard Autoresearch

| Feature | Autoresearch | metaresearch |
|---------|--------------|---------------|
| Loop | Single | Nested |
| Artifact | `train.py` | `train.py` + `program.md` |
| What improves | Model | Research strategy |
| Output | Best model | Best `program.md` |
| Validation | val_bpb | efficiency_score |

## Quick Start

```bash
uv sync
uv run prepare.py  # downloads data
git init && git add -A && git commit -m "baseline"

# Establish baseline efficiency
# Run 10 inner experiments with initial program.md
# Record baseline efficiency_score

# Outer loop iteration 1
git checkout -b outer-iteration-1
# edit program.md
git add program.md && git commit -m "outer: describe change"
# Run 10 inner experiments
# Compute efficiency_score
# Keep/revert based on improvement
```

## Based on

[karpathy/autoresearch](https://github.com/karpathy/autoresearch) - The base pattern this extends.

---

*MIT License*
