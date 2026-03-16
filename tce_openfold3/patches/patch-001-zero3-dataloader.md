# Patch 001: Fix DeepSpeed ZeRO-3 inference dataloader wrapping

## Summary

`DataModule.setup()` now wraps validation, test, and prediction datasets in
`SamplerDataset`, matching the training path so DeepSpeed ZeRO-3 can access the
expected `.datasets` attribute during inference-oriented dataloader setup.

## Notes

- Non-training modes still use only the first configured dataset, matching the
  pre-existing behavior.
- `SamplerDataset` now accepts integer indices when it wraps a single dataset,
  preserving default sequential dataloader iteration for validation, test, and
  prediction.
