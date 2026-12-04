# Screenshots to add

The generated charts already work in the README. These screenshots would add evidence from the KNIME interface. Save them in `screenshots/` using the filenames below. No need to capture all 26,565 rows.

| Priority | Filename | What to capture | What the reader should see |
|---|---|---|---|
| 1 | `01-final-workflow.png` | Expanded workflow canvas at a readable zoom, showing training/test branches, both models, Scorers, ROC checks and feature loop. | How the project fits together. Crop out unrelated desktop windows. |
| 2 | `02-tree-confusion-matrix.png` | Expanded Decision Tree Scorer, Confusion matrix tab. | Actual row 0: 14,773 and 3,390. Actual row 1: 5,417 and 2,985. Keep row/column labels visible. |
| 3 | `03-tree-cancellation-metrics.png` | Same Scorer, Accuracy statistics tab, with row 1 and the Recall/Precision/F-measure columns visible. | Recall 0.355, precision 0.468, F-measure 0.404. Keep class labels visible. |
| 4 | `04-tree-roc.png` | Expanded Decision Tree ROC view, opened in a separate large window. | The complete axes and legend showing AUC 0.604. |
| 5 | `05-feature-elimination.png` | Feature Selection Loop End Result Table. | All six rows: 0.404, 0.409, 0.409, 0.408, 0.393, 0.365 and removed feature names. |
| Optional | `06-forest-confusion-matrix.png` | Expanded forest Scorer. | Rows [18,163, 0] and [8,402, 0], showing no cancellation flags. |
| Optional | `07-training-selection.png` | Revised training Row Splitter output plus visible criterion. | 78,015 training rows and the strictly-before-cutoff comparison. |

## Add screenshots to the README

Under “How I built it,” paste this after adding the file:

```markdown
![My final KNIME workflow](screenshots/01-final-workflow.png)
```

Under the result explanation, add:

```markdown
![Expanded Decision Tree confusion matrix](screenshots/02-tree-confusion-matrix.png)
```

Add the other result screenshots to `docs/results.md`. From a file inside `docs/`, start the path with `../`:

```markdown
![Expanded Decision Tree ROC curve, AUC 0.604](../screenshots/04-tree-roc.png)

![Backward feature-elimination results](../screenshots/05-feature-elimination.png)
```

## Keep the evidence clear

Capture the expanded full-feature model for the reported 46.8% precision and 35.5% recall. Do not substitute a predictor left at the final feature-loop iteration, which may represent a different feature subset. Include the headings and class labels so a viewer can tell what the numbers mean. A larger screenshot is better than tiny text fitted into a busy desktop image.
