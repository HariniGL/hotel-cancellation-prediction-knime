# How I built and evaluated the workflows

[Project overview](../README.md) · [Run instructions](reproduce.md) · [Full feature map](feature-map.md)

## Scope and ownership

I built and executed the KNIME modeling workflows for this project. This repository covers that individual modeling work, its experiments and its business interpretation. The public hotel dataset belongs to its original creators. Wider team analysis is not represented as work done in this repository.

## The question and outcome

The models receive booking inputs and predict `is_canceled`:

- `0`: the booking ended in a completed stay / check-out.
- `1`: cancellation or no-show.

The outcome remains in the test table so the Scorer can check the prediction. It is not a model input.

I trained one combined model for both hotels. The `hotel` input allows different learned branches, but that is not the same as training and evaluating a separate model for each hotel.

## Four dates that mean different things

| Date | Meaning | Role |
|---|---|---|
| Estimated booking date | `arrival_date − lead_time` | Decide whether a booking belongs before or after the cutoff. It is reconstructed, not an original timestamp. |
| Arrival date | Recorded arrival date assembled from arrival fields | Estimate booking date and calculated departure. |
| `reservation_status_date` | When the last reservation status was set; read alongside canceled, no-show or check-out status | Exclude training outcomes recorded at/after the cutoff. |
| Calculated departure | `arrival_date + total_nights` | Extra selection rule for experiments 2 and 3. It is a proxy from recorded nights, not a separately observed planned/actual check-out timestamp. |

The original data dictionary describes nights as booked or stayed. Later reservation changes may affect these fields. That is why the date rules reduce one form of future-outcome use without establishing a fully verified point-in-time training dataset.

## How the rows were selected

1. Start with **119,390** bookings.
2. Estimated booking date before **1 January 2017**: **92,825** bookings. The other **26,565** form the test group.
3. Within the earlier group, keep final status dates before the cutoff: **82,907** training bookings. Set aside **9,918** with later recorded outcomes.
4. For experiments 2 and 3, also require calculated departure before the cutoff: **78,015** training bookings. Set aside another **4,892** early cancellations/no-shows for later-ending stays.

Final accounting: **78,015 + 4,892 + 9,918 + 26,565 = 119,390**.

The extra departure rule is a sensitivity check on historical selection. It is not proof that the first rule was invalid. All “before” tests are strict; the cutoff date itself is excluded from the earlier group.

## The three reported experiments

| Experiment | Training bookings | Inputs |
|---|---:|---|
| 1. Basic | 82,907 | `hotel`, `lead_time`, `arrival_date_month`, `market_segment`, `distribution_channel` |
| 2. Revised training + history | 78,015 | Initial five plus `is_repeated_guest`, `previous_cancellations`, `previous_bookings_not_canceled` |
| 3. Expanded | 78,015 | Previous eight plus `total_nights`, `adults`, `babies`, `reserved_room_type`, `customer_type`, `meal_clean` |

The project also explored guest history before changing the training selection. The three reported milestones keep the main comparison readable. Experiment 1 → 2 changes two things, so it cannot isolate the value of guest history. Experiment 2 → 3 holds training rows fixed and adds the six inputs.

## Why these two models?

### Decision Tree

A tree learns a sequence of questions, such as whether lead time is above a certain value. Within each branch, it may ask a different next question. It returns a class and class scores for each booking.

I chose it as an understandable starting model. I could inspect a path rather than only see a final number. The first learned tree split on `lead_time` at 25.5 days; that is an observed split, not a causal conclusion.

### Random Forest

A forest combines many randomized trees. The trees do not each receive one permanent, separate slice of future bookings; each new booking is passed to the ensemble. I tested it because combining different trees can make predictions less dependent on one tree. In these runs, it did not improve cancellation detection.

## The contribution of each KNIME stage

| Stage | What it does for this project |
|---|---|
| CSV Reader | Read the prepared input file. |
| Initial Column Filter | Exclude final status and selected outcome-based quality flags before modeling. |
| String to Date&Time | Make the date comparisons operate on dates rather than text. |
| Sorter and Row Splitters | Separate earlier training bookings, later test bookings and excluded outcomes. |
| Date Shifter and extra Row Splitter | Calculate departure and apply the extra historical selection rule. |
| Training/test Column Filters | Supply the same selected inputs to the learner and predictor. |
| Number to String | Convert only `is_canceled` into a categorical class. |
| Learner | Learn rules from training inputs and known outcomes. |
| Predictor | Produce labels and scores for later bookings. |
| Scorer | Compare actual and predicted classes; it does not choose a prediction cutoff. |
| ROC Curve | Compare ranking quality across score cutoffs. |
| Feature-selection loop | Retrain automatically after changing the eligible input subset. |

## Recorded settings

The saved configurations were created in **KNIME 5.12.0**. Configuration inspection during packaging confirmed the saved input lists matched both branches: 6, 9 and 15 columns including the target for the three milestones.

| Component | Recorded setting |
|---|---|
| Decision Tree | Gini; minimum records per node 2; “No pruning” selected and reduced-error pruning checked. |
| Tree fallback | PMML no-true-child strategy: `returnLastPrediction`. Missing-value strategy: `lastPrediction`. |
| Random Forest | 100 models; Gini; static seed `1796220466804`; saved row-sampling mode `Random`; saved column-sampling mode `SquareRoot`. |
| Forest Predictor | Soft voting off; individual class probability columns available. |
| Scorer | Actual `is_canceled` versus `Prediction (is_canceled)`; missing values Fail; inspect class 1. |
| ROC Curve | Actual target `is_canceled`; positive class `1`; include only the class-1 probability column. |
| Feature loop | Backward elimination; maximize class-1 F-measure; original eight inputs and target held static; six expanded inputs eligible for removal. |

Saved sampling mode names do not establish a particular number of records per tree, so I do not claim a sample size. The 10,000-record view/hiliting setting concerns interactive storage, not the number of bookings scored.

## Why I changed the tree fallback

The original tree produced 16 missing predictions. Some test bookings reached a category split without a matching branch, including March Complementary bookings and Aviation examples. I inspected these cases and used “Return last prediction” so the tree could fall back to the last reached node. The final reported test counts include all 26,565 bookings, rather than dropping the 16 cases.

## Checking the additional features

The loop follows:

```text
Feature Selection Loop Start (1:1)
  → copied Decision Tree Learner
  → copied Decision Tree Predictor (same test data)
  → Scorer: Accuracy statistics output
  → Row Filter: RowID = 1
  → Table Row to Variable
  → Feature Selection Loop End: maximize F-measure
```

The end receives a red flow-variable connection carrying class-1 F-measure. The removals are cumulative. Its table does not establish independent significance for each feature.

## Limits of this study

- Later experiments and feature selection reused the same test group. They are exploratory, not a fresh estimate of generalization.
- The extract does not establish exactly what was available at the original booking time.
- Duplicate-looking records were retained; a reservation identifier was not available to prove they were duplicates. No group-aware duplicate sensitivity evaluation was completed.
- Hotel-specific performance, score calibration, a seven-day forecast and financial returns were not evaluated.
- No systematic class-weighting, threshold-selection or parameter-search study was completed.
- The actual exported configurations are provided for inspection and rerunning, but the publication copies have not been reimported/executed during packaging.

If I continued, I would use a separate chronological validation period, preserve a fresh final test period, verify feature timing, and judge the model against a defined hotel action and its costs.
