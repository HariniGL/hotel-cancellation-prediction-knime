# What could a hotel do with these results?

[Back to project overview](../README.md)

## The problem I wanted to solve

A hotel has confirmed bookings, but some guests will cancel. Contacting every guest takes staff time. I asked whether booking details could produce a smaller list that contains a higher share of cancellations.

The expanded tree did that in the historical test: 46.8% of its flagged bookings canceled, compared with 31.6% of all test bookings. That is about **1.48 times the cancellation concentration**. It does not establish a profitable intervention by itself.

## Proposed action: a guest-confirmation trial

The reservations team could use the flags to prioritize a normal confirmation message asking whether the guest’s plans are unchanged. A flag would not change the booking’s terms or make a room available for resale.

My assumption is that some guests with changed plans may respond earlier. Earlier confirmation of a genuine cancellation may give the hotel more time to sell the room again. Neither guest response nor room resale was tested in this project.

Before a live trial, verify the model on fresh bookings and confirm that every input is available when the list would be produced. There is no seven-day forecast established by these experiments.

## How I would check whether it is worth doing

Compare the model-prioritized process with the current process using comparable arrival periods and the same staff time. Randomly assign eligible bookings or comparable work queues where practical, and avoid contacting the same guest in both groups. Keep the normal process for bookings not selected for the trial.

Record these outcomes for **City Hotel and Resort Hotel separately**:

| Outcome | Why management needs it |
|---|---|
| Contacts sent and staff minutes used | Understand the cost of the new process. |
| Days of advance notice before arrival | Check whether contacts actually reveal changed plans earlier. |
| Additional reservations recovered | Count room sales beyond what the usual process would have achieved. |
| Additional contribution after variable costs | Measure the value available to cover contact costs. |
| Complaints or unnecessary repeat messages | Check whether the process harms guests who still intend to stay. |

My model was evaluated across both hotels together. I cannot assume the list works equally well for each hotel.

## A worked financial example

These are **illustrative assumptions**, not actual hotel costs:

- 100 follow-ups cost €2 each, including staff time: **€200**.
- Each extra reservation recovered because of those contacts contributes €100 after variable costs.
- Two extra recovered reservations cover the contact cost.
- Three extra recovered reservations contribute €300, leaving **€100 after contact costs**.

| Extra reservations recovered per 100 contacts | Extra contribution | Contact cost | Contribution after contact cost |
|---:|---:|---:|---:|
| 0 | €0 | €200 | −€200 |
| 1 | €100 | €200 | −€100 |
| 2 | €200 | €200 | €0 |
| 3 | €300 | €200 | €100 |
| 5 | €500 | €200 | €300 |

This assumes the contact arrives early enough to act, there is demand to refill the room, future flags remain useful, and the recovered reservation would not have occurred through the usual process. Cancellation fees, lost deposits, message-system costs or additional support effort also belong in the hotel’s calculation where they apply.

## What I would not infer from the model

Of every 100 flagged bookings, about 53 stayed in the test group. The model also missed about 65% of cancellations. Those two facts rule out treating a flag as certainty.

I would not use these results alone to release rooms, set overbooking levels or make staffing decisions. I would expand a follow-up trial only if it beats the existing process after costs and without unacceptable guest impact.

The business question for the next stage is: **does this follow-up list create enough additional room contribution to justify the work?**
