# Metrics Interpretation

The included metrics were generated from the synthetic demonstration dataset.

The synthetic generator intentionally creates relatively separable benign/attack patterns so that the repository can demonstrate a complete ML workflow without requiring a large third-party dataset.

**Do not present these metrics as evidence of real-world IDS performance.**

For a stronger portfolio/research result:
1. Replace the demo CSV with a documented public benchmark dataset.
2. Keep a strict train/test split.
3. Consider a time-based or host-aware split where appropriate.
4. Report precision, recall, F1, confusion matrix and false-positive/false-negative analysis.
5. Discuss dataset imbalance and generalization.
