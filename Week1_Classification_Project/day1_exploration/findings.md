# Day 1 — Findings note
Muhammad Ayyan | Fictional electronics shop data

## 6. Five findings

1. **Multan has the most records.** The exact raw label 'Multan' appears 81 times, versus 17 for Faisalabad (4.76 times as many), as shown in Chart 1. Check the two Multan spelling variants before reporting geographic totals.
2. **USB Cable is the most frequently recorded product.** Its exact label appears in 58 records, compared with 22 for Power Bank. Review the lowercase variant before using these counts for inventory planning.
3. **The observed monthly count increased.** Chart 3 shows 56 records in September, 65 in October, and 77 in November (37.5% more than September). Two records have unusable dates; duplicates remain included. The synthetic data does not prove real demand growth.
4. **Extreme prices and quantities need review.** Median unit price is PKR 1,500, while mean is PKR 2,470.85 and one price is PKR 95,000 (63.3 times the median). One quantity is 80 (versus a median of 2). Validate these entries and the two nonpositive quantities and one zero price before estimating sales.
5. **The raw data is not ready for reliable reporting.** There are three repeated rows beyond the first occurrence (1.5% of records), six missing cells across six rows (3% of rows), one invalid calendar date, three unexpected city labels and one unexpected product label. Resolve these issues before relying on the dataset for decisions.

## 7. Two questions the dataset cannot answer

- **Why do some cities or months have more orders?** No marketing exposure, stock availability, customer population or campaign data is provided.
- **Which product is most profitable?** Unit price and quantity alone are not profit; acquisition costs, delivery costs, refunds and discounts are absent.

## Conclusion
The dataset provides a useful practice example for exploratory analysis. The results describe only a fictional raw sample. Day 2 should investigate duplicates, missing values, date parsing, category standardization and numeric anomalies. This notebook did not overwrite or clean the source CSV.
