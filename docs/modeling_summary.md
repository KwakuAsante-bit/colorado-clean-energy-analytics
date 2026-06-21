# Modeling Summary

**Authors:** Alex Agyemang Asante and Lucky Kandoje

## Methods Included

The project includes the following modeling approaches:

- ARIMA(1,1,1) for statewide clean energy employment forecasting from 2025 to 2029.
- PCA for dimensionality reduction.
- K-Means clustering with k=3 for county segmentation.
- Linear Regression, Ridge Regression, Decision Tree, and Random Forest regression for job prediction.
- Logistic Regression, Decision Tree, and Random Forest classification for above-average employment classification.

## Key Model Results

| Area | Best / Notable Result |
| --- | --- |
| Forecasting | ARIMA projects statewide core clean energy jobs to about 76,146 by 2029. |
| Regression | Random Forest achieved the best regression performance with R2 = 0.980. |
| Classification | Random Forest achieved the strongest classification accuracy at 92.7%. |
| PCA | First three principal components explain over 90% of variance in the selected predictors. |
| Clustering | K-Means identified three county profiles useful for SPARC workforce planning. |

## Important Limitation

The ARIMA model is trained on only five annual observations from 2020 to 2024. The forecast is useful as a directional planning estimate, but it should not be treated as a precise long-term forecast. A stronger time-series model would require monthly or quarterly employment data.

## Business Recommendation

Use the model outputs to support proactive workforce planning. SPARC can prioritize moderate-growth counties for apprenticeships, urban high-employment counties for advanced training, and rural low-activity counties for foundational clean-energy awareness programs.
