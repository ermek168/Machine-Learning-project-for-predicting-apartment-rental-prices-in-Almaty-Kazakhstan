# Data and provenance

The project workbook records a snapshot of advertised monthly apartment rents on Krisha.kz, dated 19 November 2026. The source ledger has 284 entries, including 257 flagged for inclusion. The model sheet has 254 rows. Three flagged records are absent from the model sheet. The workbook does not establish the reason for their omission.

The 254 model records matched the source ledger using district, complex, area, rooms, floor and building height. The corresponding recorded rents matched in all 254 cases. This is an internal consistency check. A later sample of ten screenshots showed three differences in displayed prices. The original snapshot values were retained.

The public CSV preserves the modeling row order. It omits listing IDs, the original record IDs, URLs, addresses, coordinates and complex names. A group code links rows from the same complex for evaluation. Removing identifiers does not guarantee anonymity. Original listings, screenshots and workbook files are excluded from this package.

| Field | Interpretation |
|---|---|
| district | Alatau (51), Almaly (7), Bostandyk (109), Nauryzbay (64), Turksib (23) |
| area_m2 | Apartment area, 20–154.8 m² |
| rooms | 1–4 rooms |
| floor | Apartment floor, 1–23 |
| total_floors | Building height, 5–33 floors |
| condition | new_or_recent, maintained, renovated, older_clean |
| furnishing | full or partial |
| Distance_to_MUIT_km | Straight-line distance from a representative complex point to IITU, calculated with the Haversine formula and rounded to 0.01 km |
| monthly_rent_kzt | Target, 150,000–2,000,000 KZT per month |
| complex_group | 22 group codes for evaluation only |

The workbook's distance formula uses a 6,371 km Earth radius. Floor and room counts are integers. The feature columns and target contain no missing values. The median asking price is 320,000 KZT. District and price coverage are uneven.

The data has no separate open-data license in this package. Check the underlying source terms and your permission to distribute or reuse the records before sharing them.
