# Every column and how I used it

[Project overview](../README.md) · [Methodology](methodology.md)

The prepared file has 59 columns. The final models use 14 predictors plus `is_canceled` as the outcome. E1–E3 mean the three reported experiments. “No” means I did not use it in these models; it does not mean the field is proven useless.

Every selected predictor still needs a point-in-time availability check before deployment. Being present in this extract does not prove it was known when the original booking was made.

| Column | Role | Why |
|---|---|---|
| `booking_id` | No | Artificial row identifier, not behavior. |
| `source_row` | No | Source position used for tracing records. |
| `hotel` | Yes: E1–E3 | Hotel context; one combined model. |
| `is_canceled` | Outcome only | The answer to predict, never a predictor. |
| `lead_time` | Yes: E1–E3 | Advance booking interval. |
| `arrival_date_year` | No | Date construction; not selected as an input. |
| `arrival_date_month` | Yes: E1–E3 | Seasonal context. |
| `arrival_date_week_number` | No | Alternative calendar detail, not tested. |
| `arrival_date_day_of_month` | No | Date construction; not selected as an input. |
| `stays_in_weekend_nights` | No, separately | Combined into total_nights; weekend mix untested. |
| `stays_in_week_nights` | No, separately | Combined into total_nights; weekday mix untested. |
| `adults` | Yes: E3 | Party composition. |
| `children` | No | Missing-value handling deferred; usefulness untested. |
| `babies` | Yes: E3 | Party composition. |
| `meal` | No, original form | meal_clean used instead in E3. |
| `country` | No | Not tested; needs missing/category handling. |
| `market_segment` | Yes: E1–E3 | Customer/booking market context. |
| `distribution_channel` | Yes: E1–E3 | Route used to make the booking. |
| `is_repeated_guest` | Yes: E2–E3 | Recorded previous guest relationship. |
| `previous_cancellations` | Yes: E2–E3 | Recorded prior cancellation history. |
| `previous_bookings_not_canceled` | Yes: E2–E3 | Recorded prior completed-booking history. |
| `reserved_room_type` | Yes: E3 | Reserved accommodation category. |
| `assigned_room_type` | No | May reflect later allocation; timing not verified. |
| `booking_changes` | No | Changes may happen after the prediction time. |
| `deposit_type` | No | Deposit timing/availability not verified. |
| `agent` | No | Agency identifier; encoding and timing not tested. |
| `company` | No | Company identifier; missing/encoding not tested. |
| `days_in_waiting_list` | No | May accumulate after initial booking. |
| `customer_type` | Yes: E3 | Customer/contract arrangement. |
| `adr` | No | Rate availability at booking not verified. |
| `required_car_parking_spaces` | No | Potential candidate; timing not verified. |
| `total_of_special_requests` | No | Requests may be added later; timing unverified. |
| `reservation_status` | No: outcome evidence | Would reveal final outcome directly. |
| `reservation_status_date` | Selection only | Outcome-known cutoff; not a predictor. |
| `duplicate_group_id` | No | Duplicate-review metadata, not a predictor. |
| `duplicate_group_size` | No | Duplicate-review metadata, not a predictor. |
| `duplicate_occurrence` | No | Duplicate-review metadata, not a predictor. |
| `flag_exact_duplicate` | No | Duplicate-review metadata, not a predictor. |
| `arrival_date` | Calculation only | Build estimated booking and departure dates. |
| `booking_date_estimated` | Selection only | Reconstructed date used for train/test split. |
| `total_nights` | Yes: E3 | Recorded stay length; also departure calculation. |
| `total_guests` | No | Alternative party-size summary; not tested. |
| `agent_status` | No | Derived agency-status indicator; not tested. |
| `company_status` | No | Derived company-status indicator; not tested. |
| `meal_clean` | Yes: E3 | Cleaned meal-plan category. |
| `flag_children_missing` | No | Quality-review flag; predictive use not tested. |
| `flag_country_missing` | No | Quality-review flag; predictive use not tested. |
| `flag_country_code_review` | No | Quality-review flag; predictive use not tested. |
| `flag_adr_negative` | No | Quality-review flag; predictive use not tested. |
| `flag_adr_zero` | No | Quality-review flag; predictive use not tested. |
| `flag_zero_nights` | No | Quality-review flag; predictive use not tested. |
| `flag_zero_guests` | No | Quality-review flag; predictive use not tested. |
| `flag_no_adults_with_minors` | No | Quality-review flag; predictive use not tested. |
| `flag_undefined_channel` | No | Quality-review flag; predictive use not tested. |
| `flag_status_mismatch` | No | Uses outcome/date checks; exclude from inputs. |
| `flag_status_before_booking` | No | Uses outcome/date checks; exclude from inputs. |
| `flag_canceled_after_arrival` | No | Uses outcome/date checks; exclude from inputs. |
| `flag_checkout_before_arrival` | No | Uses outcome/date checks; exclude from inputs. |
| `flag_adr_high` | No | Quality-review flag; predictive use not tested. |

The flags and identifier fields support data review and traceability. They were not added as signals for predicting cancellation. `reservation_status_date` was used only to select eligible historical outcomes, not as an input to the classifiers.
