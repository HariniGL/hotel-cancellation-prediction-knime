# Hotel cancellations: can I help a hotel decide whom to follow up with?

**My first KNIME project: building, testing and explaining hotel cancellation predictions.**
I used **machine learning classification** to predict one of two outcomes for each booking: **stay (0)** or **cancellation/no-show (1)**. I compared a Decision Tree with a Random Forest using KNIME.

A booking looks like future business. If the guest later cancels, the hotel may have little time to sell that room again. I wanted to understand whether booking information could help the reservations team spot some of those cases earlier.

My business question was simple:

> If the team cannot follow up with every guest, can a model help it decide whom to contact first?

I built the KNIME workflows, tested two models, checked which extra booking details helped, and worked through what the results would actually mean for a hotel manager. This repository covers my individual KNIME work. Other analysis from the wider course project is outside its scope.

## Short on time? Start here

- **What I found:** [the result in everyday language](#what-i-found).
- **What changed between experiments:** [three experiments, explained](#the-three-experiments).
- **What a hotel could do:** [the business recommendation](#what-i-would-recommend-to-the-hotel).
- **Want the detail?** [Methodology](docs/methodology.md), [results](docs/results.md), [all 59 columns](docs/feature-map.md), or the [full report](reports/hotel-cancellation-business-report.pdf).

## What I found

My expanded Decision Tree flagged **6,375 of 26,565 test bookings** as likely cancellations. Of those flags:

- **2,985 bookings canceled or became no-shows.**
- **3,390 bookings stayed.**

So, out of every **100 flagged bookings, about 47 canceled and 53 stayed**. The model caught about **36 out of every 100 actual cancellations**. It did not identify a list of guests who would definitely cancel.

There is a business opportunity worth testing: about **32% of all test bookings canceled**, compared with **47% of the flagged group**. The model concentrated cancellations into a smaller list. It flagged about **24% of bookings and captured 36% of cancellations**.

That makes the list a possible starting point for targeted follow-ups. Whether those contacts would earn money or save time still needs a trial.

![Correct and incorrect cancellation flags from the expanded Decision Tree](images/cancellation-flags.png)

The Random Forest did not improve cancellation detection in my final experiment. It predicted “stay” for every test booking. That was a useful reminder to look beyond the headline accuracy number.

## The three experiments

A **feature** is simply a piece of information supplied to a model, such as hotel type or length of stay.

| Experiment | What I changed | Why I tried it |
|---|---|---|
| **1. Basic booking details** | Five inputs: hotel, lead time, arrival month, market segment and booking channel. 82,907 training bookings. | Establish a starting point. |
| **2. Revised training + guest history** | Add repeat-guest status and two previous-booking counts. Keep only stays calculated to finish before the cutoff. 78,015 training bookings. | Check a different historical training group and add recorded guest history. |
| **3. Expanded booking details** | Keep experiment 2’s training group. Add stay length, adults, babies, reserved room type, customer type and meal plan. | See whether the details of the stay improve cancellation detection. |

Experiments 2 and 3 are the clearest feature comparison because they use the same training bookings. Experiments 1 and 2 change both the training group and guest-history inputs, so their effects are not isolated.

### How did the models perform?

**Precision:** when the model flags a cancellation, how often is it correct?

**Recall:** out of all bookings that really canceled, how many did it catch?

| Experiment | Model | Cancellation precision | Cancellation recall |
|---|---|---:|---:|
| 1. Basic details | Decision Tree | 39.1% | 21.9% |
| 1. Basic details | Random Forest | 69.1% | 3.3% |
| 2. Revised + history | Decision Tree | 38.9% | 20.5% |
| 2. Revised + history | Random Forest | No flags | 0.0% |
| 3. Expanded details | Decision Tree | **46.8%** | **35.5%** |
| 3. Expanded details | Random Forest | No flags | 0.0% |

“No flags” means precision is undefined because the model did not predict any cancellations.

Adding the six extra booking details helped the tree identify **1,266 more cancellations**, while also producing **694 more false alarms**. Its ability to rank cancellations above stays remained limited: ROC AUC changed from **0.603 to 0.604**. AUC is a ranking measure, not percent accuracy.

## What I would recommend to the hotel

**Try a small, measured guest-confirmation trial after checking that the model’s inputs are available at the time of use.** Give the reservations team a follow-up list, ask guests whether their plans are still current, and compare it with the hotel’s existing follow-up process using the same staff time.

The assumed benefit is earlier notice of changed plans, giving the hotel a better chance to refill a room. I did not measure that benefit in this project.

Here is a simple financial example—not a forecast:

| Assumption or outcome | Example amount |
|---|---:|
| Contact 100 flagged guests at €2 each, including staff time | €200 cost |
| Recover three **additional** reservations, contributing €100 each after variable costs | €300 contribution |
| Contribution after contact cost | **€100** |

The word **additional** matters. A room that would have sold anyway is not a benefit created by the model. [Read the proposed trial and assumptions](docs/business-case.md).

Because about 53 of every 100 flagged guests still stayed, a flag alone should not trigger release of a room or a deposit demand. The study also did not establish an occupancy forecast or a profitable overbooking policy.

<details>
<summary><strong>How I built it, which inputs helped, and what I learned</strong></summary>

### Which additional details helped?

I used KNIME’s backward feature-elimination loop to test removing the six added inputs automatically. The original eight predictors stayed in place.

Removing **adults** and **babies** did not hurt the displayed F-measure. Removing **reserved room type** and then **total nights** caused larger declines along the tested sequence. This suggests room type and stay length were useful in this experiment.

The best displayed F-measure was **0.409**, versus **0.404** with all six inputs. This small change is exploratory. The loop is not proof of statistical significance or a standalone importance ranking. [See the removal table](docs/results.md#which-additional-inputs-helped).

### How I built it

I used **KNIME Analytics Platform** for the model workflows:
This is the KNIME workflow I built, from preparing the booking data to training and evaluating the models.
![My final KNIME workflow](screenshots/Picture1.png)
```text
Prepared booking data
  → date-based training/test selection
  → matching input columns in both branches
  → Decision Tree / Random Forest Learner
  → Predictor
  → Scorer and ROC Curve
  → automated feature-removal check
```

I trained on earlier bookings and evaluated on later bookings, with **1 January 2017** as the cutoff. I also excluded training bookings whose final outcome had not been recorded by that date. The test group stayed at **26,565 bookings**.

![How the booking groups were selected](images/training-test-selection.png)

The [methodology](docs/methodology.md) explains the dates, model settings, fallback for missing predictions, and workflow connections.

### What this project taught me

- A working model is not automatically useful for a business decision.
- Accuracy can hide failure: “everyone stays” is 68.4% accurate here but catches no cancellations (Eg.Random Forest).
- More trees did not mean better cancellation detection in these runs.
- Some extra booking details helped; adding features alone did not create a strong ranking model.
- The cost of acting on a prediction matters as much as the score.

Later experiments reused the same test group. I treat them as exploratory, and I would confirm any chosen model on fresh data before a live decision. Recorded booking details may also contain later changes, so true booking-time availability needs checking.


</details>

## Explore or run the project

| Folder | What is inside |
|---|---|
| [workflows](workflows/README.md) | Three configuration-only `.knwf` archives copied from my saved workflows. |
| [data](data/README.md) | Compressed prepared input, dataset attribution and a schema. |
| [results](docs/results.md) | Exact counts, metrics and feature-removal results. |
| [docs](docs/) | Business case, method, feature map, screenshot guide and sources. |
| [reports](reports/) | The readable business report. |
| [images](images/) | Charts and saved workflow previews. |

Start with [the run instructions](docs/reproduce.md). The archives retain model settings and canvas layout but omit cached execution results. Import and numerical reruns have not been revalidated during packaging; the reported results come from my completed project runs.

## Data and related work

I used the public **Hotel Booking Demand** dataset by **Nuno António, Ana de Almeida and Luís Nunes**, available through [Jesse Mostipak’s Kaggle page](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand). It contains **119,390 bookings** for a city hotel and a resort hotel. The prepared project file has **59 columns**; the original public data has 32.

The data is attributed separately under **CC BY 4.0**, as listed in Kaggle’s public metadata when this package was prepared. The [data notes](data/README.md) describe the derived file. I retained duplicate-looking records rather than assume identical attributes meant the same reservation.

I also reviewed public projects using this dataset for ideas on presenting the problem and explaining business trade-offs. Their results were not used as mine, and different data splits and features prevent a direct score comparison. [Sources and related projects](docs/sources.md).
