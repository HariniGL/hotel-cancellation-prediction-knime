# Data source and prepared input

## Original public dataset

- **Dataset:** Hotel Booking Demand.
- **Creators:** Nuno António, Ana de Almeida and Luís Nunes.
- **Paper:** *Hotel booking demand datasets*, Data in Brief 22 (2019), 41–49. [DOI](https://doi.org/10.1016/j.dib.2018.11.126).
- **Kaggle distribution:** [Jesse Mostipak’s Hotel Booking Demand page](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).
- **Dataset license recorded by Kaggle’s public API on 3 December 2026:** Attribution 4.0 International (CC BY 4.0). [License terms](https://creativecommons.org/licenses/by/4.0/).
- **Metadata endpoint checked:** https://www.kaggle.com/api/v1/datasets/list?search=hotel-booking-demand&page=1

## Changes in the project file

The original public dataset has 32 columns. The supplied project preparation produced a 59-column file, adding trace identifiers, reconstructed dates, stay/guest totals, cleaned categories and quality-review flags. It retains all 119,390 rows, including duplicate-looking records. This repository uses the prepared file as the modeling input; it does not claim to reconstruct every prior cleaning operation from the original raw CSV.

The date and modeling transformations performed in KNIME are documented in [methodology](../docs/methodology.md). The [feature map](../docs/feature-map.md) accounts for all 59 input columns and their role. These additions and the gzip compression are modifications to the original dataset distribution; the original creators are not endorsing the model or its conclusions.

## Included file

- Compressed: `hotel_bookings_cleaned.csv.gz`.
- Extracted filename: `hotel_bookings_cleaned.csv`.
- Rows: **119,390**.
- Columns: **59**.
- SHA-256 of the extracted CSV: `b1cf0debf094dd3579f3c4d53344f2aabd5c3f3f024080e32156f6f17c44b246`.

Run `python scripts/prepare_data.py` from the repository folder to extract and verify it, or use a gzip-compatible archive utility. The extracted CSV is ignored by Git to avoid storing a second, larger copy.

`schema.csv` lists the input columns. Local computer paths, credentials and cached KNIME execution tables are not part of this data file.
