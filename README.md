# Offer-Renege Prediction for an IT Hiring Firm

**Which candidates accept a job offer and then never join?** An HR-analytics study for a talent-acquisition firm that hires for IT-services clients, covering **12,333 accepted offers** in one year, of which **3,608 (29.25%) reneged**.

*Individual end-term project, BUAN304 Business Application of Analytics, FLAME University (April 2026).*

## Findings
- **7 of 8 categorical factors** are linked to reneging (chi-square, α = 0.05). Employee referrals renege at **20.0%** against **36.6%** for agency hires. No candidate who had to relocate reneged.
- **Notice period** shows the biggest gap: renegers serve about **47 days** against 34 for joiners (t = −27.18, p < 0.001).
- **Logistic regression** on 9,011 complete records kept 6 predictors, all significant at p < 0.01: notice period, expected and offered CTC hike, relevant experience, age and a joining-date extension request.
- **Choosing the cutoff:** at 0.50 the model catches only 0.9% of renegers. At **0.30**, sensitivity rises to 17.6% with 35.1% precision, which directs HR follow-up at the **~8% highest-risk candidates**.

## Recommendations
- Give candidates with long notice periods senior follow-up after the offer: each extra day of notice raises the odds of reneging by about 2%.
- Spend retention money on joining bonuses for the highest-risk group rather than higher pay for everyone.
- Treat a request to extend the joining date as a chance to confirm intent, since those candidates renege *less*.

## Files
```
logistic_regression.py   fits the three logistic models and prints coefficient tables
docs/final-report.pdf    31-page report: descriptive, inferential and predictive analysis
```
The case dataset belongs to the course case and is not shared here. The script expects an Excel file with a `Data` sheet: `python logistic_regression.py <dataset.xlsx>`.

**Tools:** Python · pandas · statsmodels · Excel
