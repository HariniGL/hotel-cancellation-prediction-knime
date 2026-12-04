# Open and rerun the project

[Project overview](../README.md)

## What is included

The repository includes three `.knwf` archives assembled from the saved workflow configurations and a compressed copy of the exact prepared CSV used by the project. The publication copies omit cached execution outputs and stored learned models. Their node settings and layout remain available for inspection and rerunning.

**Import and numerical re-execution have not been validated during packaging.** The original runs produced the results documented here; do not treat a successful archive check as proof of a successful rerun.

## 1. Get KNIME and the files

The saved workflows were created with **KNIME Analytics Platform 5.12.0**. Use a compatible version with the base machine-learning, Date&Time, views and feature-selection nodes listed in [the manifest](../workflows/manifest.json). If KNIME requests a missing extension during import, install the corresponding node extension for your version.

Download this repository as a ZIP and extract it.

## 2. Unpack the prepared input

The exact input is `data/hotel_bookings_cleaned.csv.gz`. Extract it using an archive utility that supports gzip, or run this optional helper from the repository folder:

```text
python scripts/prepare_data.py
```

That helper uses only Python’s standard library. It does not train a model. It creates `data/hotel_bookings_cleaned.csv` and checks its checksum.

The prepared file has 119,390 rows and 59 columns. The raw Kaggle CSV is not a direct replacement: it has 32 original columns and lacks the derived dates, meal category and review fields expected by these saved readers. [Data notes](../data/README.md).

## 3. Import a workflow

In KNIME, use **Import workflow** to select a `.knwf` archive from `workflows/`. Menu wording varies by KNIME interface. Start with `01_basic_booking_details.knwf` or open `03_expanded_features_and_selection.knwf` to inspect the final work.

## 4. Point the CSV Reader to the input

Open the workflow’s **CSV Reader**. Select the extracted `data/hotel_bookings_cleaned.csv` on your computer. The original saved reader refers to a KNIME space-relative filename, so selecting a local file is necessary when the repository is opened in a different location. Save the configuration and execute the reader.

Do not insert the outcome as a predictor, change the row order, deduplicate or alter the derived data if you want a comparable rerun.

## 5. Run and check the row counts

Execute the main preparation branch, learners, predictors and Scorers. Check:

| Check | Expected rows |
|---|---:|
| CSV Reader | 119,390 |
| Estimated booking date before cutoff | 92,825 |
| Original outcome-known training group | 82,907 |
| Revised training group | 78,015 |
| Test Predictor output | 26,565 |

Experiments 2 and 3 use the revised training group. Class 1 includes cancellation and no-show. The Scorer compares `is_canceled` with `Prediction (is_canceled)` and fails on missing predictions.

## 6. View the outputs

- **Scorer:** confusion matrix and class-1 precision/recall.
- **ROC Curve:** actual target `is_canceled`, positive class `1`, only the cancellation probability column included.
- **Feature Selection Loop End:** execute it to run backward elimination; inspect the Result Table.

The feature loop trains multiple models and can take longer than one ordinary learner run. Its Predictor also needs the unchanged test-data branch. Its final score is class-1 F-measure, maximized rather than minimized.

There is no reason to install the unused Global Feature Importance Hub component to rerun the documented elimination loop; that component did not generate the reported feature results.

## If a rerun differs

First check the input checksum, feature lists on both branches, date comparisons, target conversion and tree fallback. Then compare versions and random seeds. Record a changed result rather than overwrite the historical results table silently.

Exact numerical equality is not guaranteed across software versions, changed preprocessing or different learner randomness. The repository contains the historical results as an audit record.

Official guidance: [KNIME user guide](https://docs.knime.com/ap/latest/analytics_platform_user_guide/index.html) and [file-handling guide](https://docs.knime.com/ap/latest/analytics_platform_file_handling_guide/).
