# Colorado Clean Energy Employment Analytics

**Authors:** Alex Agyemang Asante and Lucky Kandoje

## Project Overview

This project analyzes and forecasts clean energy employment across Colorado counties to support proactive workforce development planning. The work focuses on identifying high-growth counties, understanding clean energy employment patterns, and supporting data-driven training investment decisions for programs such as SPARC.

## Business Problem

Colorado is working toward a 100% renewable electric grid by 2040. Workforce programs need better evidence about where clean energy jobs are growing so they can prepare training resources before regional labor shortages emerge.

## Dataset

- File: `data/colorado_clean_energy_final.csv`
- Geography: Colorado county
- Time period: 2020-2024
- Observations: 320
- Counties: 64
- Key target: `core_clean_energy_jobs`

## Methods Used

- Exploratory data analysis
- Time-series forecasting with ARIMA
- PCA for dimensionality reduction
- K-Means clustering for county segmentation
- Regression models for job prediction
- Classification models for above-average job concentration

## Key Findings

- Colorado recorded 71,853 statewide core clean energy jobs in 2024.
- Adams County had the highest county-level core clean energy employment in 2024.
- The project identifies county clusters that can help prioritize workforce development and clean energy training programs.
- Predictive modeling supports a shift from reactive workforce planning to proactive county-level investment.
- Random Forest was the strongest regression model in the final report, with R2 = 0.980.
- Random Forest was also the strongest classification model, with 92.7% accuracy.
- The ARIMA forecast is included as a directional planning estimate because only five annual observations are available.

## Repository Structure

```text
README.md
data/
notebooks/
reports/
presentation/
docs/
charts/
src/
```

## Main Files

- `reports/colorado_clean_energy_report.docx` - final written report
- `presentation/colorado_clean_energy_presentation.pptx` - final presentation
- `data/colorado_clean_energy_final.csv` - cleaned modeling dataset
- `notebooks/colorado_clean_energy_analysis.ipynb` - reproducible analysis notebook
- `docs/project_outline.docx` - project outline
- `docs/dataset_layperson_explanation.docx` - plain-English dataset documentation
- `docs/modeling_summary.md` - concise model results and limitations
- `docs/business_recommendations.md` - business recommendations for SPARC-style workforce planning
- `data/model_performance_summary.csv` - standalone model performance table
- `data/random_forest_feature_importance_summary.csv` - standalone feature importance table

## Charts

- Statewide jobs trend: `charts/statewide_core_clean_energy_jobs.png`
- Actual vs. forecast trend: `charts/actual_vs_forecast_clean_energy_jobs.png`
- Top counties by latest-year jobs: `charts/top_counties_core_clean_energy_jobs.png`
- Top counties by annual growth: `charts/top_counties_job_growth.png`
- Jobs vs. income cluster view: `charts/jobs_vs_income_clusters.png`
- Random Forest feature importance: `charts/random_forest_feature_importance_summary.png`

## How To Reproduce

Run the notebook:

```text
notebooks/colorado_clean_energy_analysis.ipynb
```

Or run the summary script:

```bash
python src/summarize_clean_energy.py
```

## Skills Demonstrated

Python, pandas, predictive analytics, ARIMA, Random Forest, PCA, K-Means clustering, classification modeling, data visualization, business analytics, workforce analytics, and GitHub project documentation.
