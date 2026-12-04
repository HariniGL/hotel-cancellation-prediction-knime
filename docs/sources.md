# Sources and presentation references

## Dataset and technical definitions

1. António, de Almeida and Nunes (2019), [Hotel booking demand datasets](https://doi.org/10.1016/j.dib.2018.11.126). Original data dictionary and source attribution.
2. [Jesse Mostipak’s Kaggle distribution](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand). Kaggle’s public metadata listed **Attribution 4.0 International (CC BY 4.0)** when checked on 3 December 2026.
3. Google, [Accuracy, recall, precision and related metrics](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall). Metric definitions and why accuracy alone can mislead.
4. Google, [ROC and AUC](https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc). Ranking quality and the random-reference line.
5. Google, [Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets). Why a separate validation period and fresh test data matter.
6. KNIME, [Control and orchestration cheat sheet](https://www.knime.com/files/control_orchestration_cheatsheet.pdf). Feature Selection Loop Start/End.
7. KNIME, [user guide](https://docs.knime.com/ap/latest/analytics_platform_user_guide/index.html) and [file-handling guide](https://docs.knime.com/ap/latest/analytics_platform_file_handling_guide/). Workflow import and reader-path configuration.
8. scikit-learn, [Random forests and randomized tree ensembles](https://scikit-learn.org/stable/modules/ensemble.html#random-forests-and-other-randomized-tree-ensembles). General ensemble explanation; the models in this repository were built in KNIME, not scikit-learn.

## Related projects reviewed for presentation ideas

I reviewed these public repositories while preparing this portfolio. Their authors’ own descriptions were used as references for presentation, not as independent verification of model quality.

| Public project | What I learned for this repository | What I did not carry over |
|---|---|---|
| [Happytyagi1 / hotel-booking-cancellation](https://github.com/Happytyagi1/hotel-booking-cancellation) | Put the dataset, modeling stages and evaluation measures in a visible sequence. | Its reported split, deduplication, tuning and threshold work. Mine uses the documented date rules and retained records. |
| [rcohngru / hotel-cancellations](https://github.com/rcohngru/hotel-cancellations) | Connect prediction errors to a clearly stated business action and cost assumptions. | Its overbooking assumptions, profit values, threshold or conclusions. My example concerns follow-up contacts and is illustrative. |
| [Randsalem19 / hotel-booking-demand-analysis](https://github.com/Randsalem19/hotel-booking-demand-analysis) | Separate the business problem, data notes, reproduction instructions and supporting reports. | Its hypothesis tests, descriptive findings or code. Those are not experiments performed here. |

All three reference the Hotel Booking Demand dataset. Their code, results and figures were not copied into this repository. I did not find or reproduce an identical KNIME workflow through this review.

## Why I do not compare headline scores with other projects

The same dataset name does not imply the same experiment. A random split versus a later-booking test, different duplicate handling, feature availability and label selection can change the task substantially. A higher number elsewhere is a reason to inspect the method, not to present another author’s score as a target this project achieved.
