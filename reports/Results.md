# Evaluating the rent estimator

The validation-selected random forest made an average absolute error of **83,088 KZT per month** on the 39 reserved listings. In the largest miss, the advertised price was 1,500,000 KZT and the prediction was 704,608 KZT. A mean error cannot serve as a guarantee for an individual apartment.

## Experimental design

Seed 42 generates the original row split with 177 training, 38 validation and 39 test examples. Numeric scaling and categorical encoding use the training partition. Only the neural networks use a standardized target, also fitted within the training partition. The complex group and rent are excluded from model inputs.

| Experiment | Comparison | Validation MAE in KZT |
|---|---|---|
| E1 | Linear regression / random forest / 32-unit MLP / DNN | 117,536 / 65,642 / 93,835 / 80,865 |
| E2 | One ReLU layer with 16 / 32 / 64 units | 109.4k / 93.8k / 89.1k |
| E3 | ReLU / Tanh at 64 units | 89.1k / 112.3k |

The final MLP uses 64 ReLU units. The DNN uses 64 and 32 ReLU units. Training uses Adam, a learning rate of 0.001, batches of 16 and at most 30 epochs. Validation MSE selects the checkpoint with patience 5. The forest contains 100 trees of maximum depth 5.

## Two evaluation questions

| Question | Method | Random forest MAE |
|---|---|---:|
| How well does the model estimate other listings in represented complexes? | Original 39-row test split | 83,088 KZT |
| How well does it transfer to unseen complexes? | Five-fold GroupKFold across 22 complexes | 119,540 KZT |

The grouped check refits the preprocessing and forest inside each fold. It pools all 254 absolute errors with one prediction per listing. The training sizes and test composition differ between protocols. The gap cannot be attributed solely to the grouping.

Five separate example inputs averaged 51,924 KZT in absolute difference from their entered asking prices. They are illustrative and are excluded from the formal evaluation.

## Reproduction

The recorded Python run used Python 3.14, NumPy 2.4.2, pandas 2.3.3 and scikit-learn 1.9.1. Small numerical differences are possible across versions. See the [notebook](../notebooks/Almaty_Rent_Project.ipynb) for the complete comparison and the [README](../README.md) for setup.
