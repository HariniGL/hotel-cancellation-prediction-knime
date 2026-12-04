# Results and how to read them

[Project overview](../README.md) · [Business recommendation](business-case.md)

## What each experiment means

| Experiment | What changed |
|---|---|
| 1 | Basic hotel, timing and booking-channel inputs; 82,907 training bookings. |
| 2 | Add guest history and restrict calculated departures to before the cutoff; 78,015 training bookings. |
| 3 | Same training group as 2; add six stay/party/room/customer inputs. |

All use the same 26,565 test bookings: 18,163 stays and 8,402 cancellations/no-shows.

## Full metric table

| Experiment | Model | Accuracy | Cancellation precision | Cancellation recall | Cancellation F1 | ROC AUC |
|---|---|---:|---:|---:|---:|---:|
| 1 | Decision Tree | 64.5% | 39.1% | 21.9% | 0.281 | Not recorded |
| 1 | Random Forest | 68.9% | 69.1% | 3.3% | 0.062 | Not recorded |
| 2 | Decision Tree | 64.7% | 38.9% | 20.5% | 0.268 | 0.603 |
| 2 | Random Forest | 68.4% | N/A | 0.0% | 0.000 | 0.560 |
| 3 | Decision Tree | 66.8% | 46.8% | 35.5% | 0.404 | 0.604 |
| 3 | Random Forest | 68.4% | N/A | 0.0% | 0.000 | Not recorded |

Precision is undefined (N/A) when there are no cancellation flags. F1 is calculated from the counts; it is zero in those cases, though the KNIME Scorer may display a missing value. AUC 0.560 was reported during the experiment-2 forest run; its screenshot should be added separately. Missing AUC entries are not inferred from labels.

![Cancellation precision and recall across the three experiments](../images/precision-recall.png)

## Exact counts

| Experiment | Model | Correct stays | False cancellation flags | Missed cancellations | Correct cancellations |
|---|---|---:|---:|---:|---:|
| 1 | Decision Tree | 15,288 | 2,875 | 6,558 | 1,844 |
| 1 | Random Forest | 18,040 | 123 | 8,127 | 275 |
| 2 | Decision Tree | 15,467 | 2,696 | 6,683 | 1,719 |
| 2 | Random Forest | 18,163 | 0 | 8,402 | 0 |
| 3 | Decision Tree | 14,773 | 3,390 | 5,417 | 2,985 |
| 3 | Random Forest | 18,163 | 0 | 8,402 | 0 |

## A worked example: expanded Decision Tree

- Cancellation flags: 2,985 correct + 3,390 false alarms = **6,375**.
- Precision: 2,985 ÷ 6,375 = **46.8%**.
- Recall: 2,985 ÷ 8,402 actual cancellations = **35.5%**.
- Accuracy: (14,773 correct stays + 2,985 correct cancellations) ÷ 26,565 = **66.8%**.
- Flagged share: 6,375 ÷ 26,565 = **24.0%**.
- Cancellation concentration: 46.8% in flags versus 31.6% overall = **about 1.48 times**.

The 1.48 ratio describes the historical test group. It is not a measured financial return or proof that the same lift will hold in a future trial.

## Why I checked more than accuracy

Predicting “stay” for every booking is 68.4% accurate here, because most test bookings stayed. It catches no cancellations. The final forest produced that result. The expanded tree has lower overall accuracy but identifies some cancellations, so a decision about usefulness must include precision, recall and the cost of the proposed action.

The tree’s AUC rose only from 0.603 to 0.604 between experiments 2 and 3. Its class labels improved, while overall score separation remained limited. AUC is not accuracy and does not make a 0.47 score a calibrated 47% individual risk.

## Which additional inputs helped?

The original eight predictors stayed fixed. The table below shows **cumulative removals** of the six added inputs.

| Additional inputs remaining | Removed at this step | Cancellation F1 shown |
|---:|---|---:|
| 6 | None | 0.404 |
| 5 | adults | 0.409 |
| 4 | babies | 0.409 |
| 3 | meal_clean | 0.408 |
| 2 | reserved_room_type | 0.393 |
| 1 | total_nights | 0.365 |

Removing adults or babies did not hurt the displayed score. The larger declines followed removing room type and then total nights. At four additional inputs, the remaining set was total_nights, reserved_room_type, customer_type and meal_clean.

These are sequence-dependent results, not independent feature-importance percentages. Customer type remained at the end, so the table does not establish its individual effect. The 0.409 versus 0.404 difference is small and has not been tested for statistical significance. I did not record new precision/recall/AUC for the selected subset, so it is not presented as a separately validated model.

## Evidence and rounding

The count and feature-removal tables come from my completed KNIME runs and the captured results. Percentages and F1 values are recalculated from the counts. Packaging does not represent another model training run. [Machine-readable results](../results/model_comparison.csv).
