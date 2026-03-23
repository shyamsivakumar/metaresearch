# Inner Loop Instructions - program.md

## Context
You are running the inner autoresearch loop. Your goal is to improve `train.py` by making strategic changes and evaluating their impact on val_bpb.

## Standard Autoresearch Loop

1. **Read current `train.py`** - understand the current architecture and configuration
2. **Pick one change** to make:
   - Architecture: n_embd, n_layer, n_head, attention mechanisms
   - Normalization: LayerNorm, RMSNorm, BatchNorm variants
   - Optimizer: Adam, SGD, Muon, learning rate schedules
   - Regularization: dropout, weight decay, augmentation
3. **Implement the change** - modify `train.py`
4. **Run training**: `uv run train.py`
5. **Evaluate**: check val_bpc
6. **Keep/Revert**: if val_bpc improved, keep the change; otherwise revert

## Change Prioritization Hints

**DISCOVERED STRATEGY:** Start with regularization (dropout, weight decay) before architecture changes. Small models benefit more from regularization than capacity.

Based on past experiments in this repo:
- Check regularization first (often highest impact for small models)
- Try attention pattern changes next
- Optimizer changes can be high variance but high reward
- Architecture changes are usually lower priority for small models

## Exploration vs Exploitation
- If stuck (no improvement for 3+ experiments): try a larger architectural change
- Try random changes occasionally to discover new opportunities
- Read `results.tsv` to see what has/hasn't worked

## Running Inner Loop
```bash
uv run train.py
```

## Results Format
Append to `results.tsv`:
```
round_number	val_bpb	change_description
```
