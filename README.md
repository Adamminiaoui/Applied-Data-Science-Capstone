# SpaceX Falcon 9 Landing Prediction Portfolio

This repository contains a complete walkthrough of the IBM Applied Data Science Capstone project segments, culminating in an interactive dashboard and machine learning models that predict Falcon 9 first-stage landing success.

## Project Highlights

- **Data Wrangling & Feature Engineering** (`labs-jupyter-spacex-Data wrangling-v2.ipynb`)
  - Cleaned launch records, generated success labels, explored landing outcomes, and prepared features such as orbit counts and one-hot encodings.

- **SQL Exploration** (`jupyter-labs-eda-sql-coursera_sqllite.ipynb`)
  - Loaded launch data into SQLite, answered analytic questions (launch successes per site, payload aggregates, booster history) using SQL queries.

- **Exploratory Data Analysis & Visualization** (`jupyter-labs-eda-dataviz-v2.ipynb`)
  - Visualized relationships between payload, orbits, and success rate; created additional temporal features; quantified feature dimensions used for modeling.

- **Geospatial Analysis with Folium** (`lab-jupyter-launch-site-location-v2.ipynb`)
  - Built an interactive Folium map with launch sites, outcome markers, coastline/highway proximity analysis, and custom overlays.

- **Interactive Dashboard** (`spacex_dash_app.py`)
  - Crafted a polished Plotly Dash app with Bootswatch styling, KPI cards, interactive filters, and responsive visuals. Run locally via `py -3.13 spacex_dash_app.py` and open `http://127.0.0.1:8050/`.

- **Machine Learning Pipeline** (`SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb`)
  - Standardized features, split train/test sets (18 test records), tuned Logistic Regression, SVM, Decision Tree, and KNN with `GridSearchCV`.
  - Best validation accuracy: Decision Tree (≈0.90), though Logistic Regression and SVM generalized best on test data (≈0.83 accuracy each).

## Key Findings

- Launch success rates vary by site; CCAFS SLC-40 and KSC LC-39A show strong performance.
- Payload mass has a nuanced relationship with landing success—success probability rises within mid-range payloads.
- Proximity analysis confirms launch sites balance access (highways/rail) and safety (coastline distance).
- Logistic Regression and SVM offered the most reliable generalization, while Decision Trees required careful tuning to avoid overfitting.

## Running the Dashboard

```powershell
cd "c:\Users\Adam\Documents\Applied Data Science Capstone"
py -3.13 spacex_dash_app.py
```

Open `http://127.0.0.1:8050/` in the browser to explore launch performance interactively.

## Next Steps

- Extend the dashboard with feature importance and trend analyses.
- Evaluate ensemble models (Random Forest, Gradient Boosting) for improved predictive accuracy.
- Deploy the dashboard to a cloud platform (Heroku, Render, Azure) for easy sharing.

---
Built with Python 3.13, pandas, scikit-learn, Folium, and Plotly Dash.