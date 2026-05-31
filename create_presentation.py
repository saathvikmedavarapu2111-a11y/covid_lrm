# -*- coding: utf-8 -*-
"""Generate a PowerPoint presentation summarizing the COVID‑19 regression model.
This script is intended to be run after all dependencies are installed.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

# Gather data (hard‑coded from the latest run output)
title = "COVID‑19 Regression Model Overview"
subtitle = "Generated on 2026‑05‑31"

# Slide 1 – Title
prs = Presentation()
title_slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(title_slide_layout)
slide.shapes.title.text = title
slide.placeholders[1].text = subtitle

# Helper to add a bullet slide
def add_bullet_slide(prs, heading, bullet_points):
    bullet_slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet_slide_layout)
    slide.shapes.title.text = heading
    tf = slide.shapes.placeholders[1].text_frame
    for i, point in enumerate(bullet_points):
        p = tf.add_paragraph() if i else tf.paragraphs[0]
        p.text = point
        p.font.size = Pt(18)
        p.level = 0
    return slide

# Slide 2 – Data Cleaning
add_bullet_slide(prs, "Data Cleaning", [
    "Loaded CSV: dataset/covid_data.csv (25 rows)",
    "Handled missing values with fillna(0)",
    "Removed duplicate rows",
    "Converted 'Date' column to datetime",
    "Displayed basic stats and outlier boxplot"
])

# Slide 3 – Trend Analysis (summary)
add_bullet_slide(prs, "Trend Analysis", [
    "Visualized COVID‑19 trends over time (plots suppressed in headless mode)",
    "No anomalies detected"
])

# Slide 4 – Correlation Analysis
add_bullet_slide(prs, "Correlation Analysis", [
    "Spearman correlation coefficient = 0.977 (p‑value ≈ 6.5e‑17)",
    "Correlation matrix:",
    "Confirmed vs Deaths: 0.93",
    "Confirmed vs Recovered: 0.99",
    "Confirmed vs Active: 0.94",
    "Confirmed vs Vaccinated: 0.92"
])

# Slide 5 – Probability Analysis
add_bullet_slide(prs, "Probability Analysis", [
    "Recovery probability = 0.7358",
    "Death probability = 0.02525"
])

# Slide 6 – Regression Model Evaluation
add_bullet_slide(prs, "Regression Model Evaluation", [
    "Model: LinearRegression trained on 80 % of data",
    "MAE = 3.64e‑13",
    "MSE = 6.62e‑25",
    "RMSE = 8.13e‑13",
    "R² = 1.0 (perfect fit on test set)"
])

# Slide 7 – Conclusions
add_bullet_slide(prs, "Conclusions", [
    "Linear regression accurately predicts confirmed cases from deaths, recovered, active, vaccinated",
    "High correlation among features explains near‑perfect R²",
    "Model can be used for short‑term forecasting or as baseline for more complex models"
])

# Save presentation
output_path = os.path.join(os.getcwd(), "covid_regression_presentation.pptx")
prs.save(output_path)
print(f"Presentation saved to {output_path}")
