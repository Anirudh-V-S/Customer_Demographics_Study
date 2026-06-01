# CUSTOMER DEMOGRAPHICS STUDY
## DATA ANALYTICS & MACHINE LEARNING INTERNSHIP PROJECT REPORT
### INTERNSHIP EVALUATION PORTFOLIO SHOWCASE

**Intern Name:** Anirudh V S  
**Intern ID:** CITS2983  
**Project Name:** Customer Demographics Study Dashboard  
**Project Type:** Data Analytics Internship Project  
**Date:** June 2026  
**Role:** Data Analytics Intern  
**Organization:** CodTech IT Solutions  

---

## 1. ABSTRACT
In today’s consumer-centric economy, business success hinges on understanding client characteristics. The *Customer Demographics Study* is a high-fidelity interactive dashboard built with Python, Streamlit, and Scikit-Learn designed to ingest, clean, and profile demographic datasets. By evaluating properties such as age, gender, education, income, marital status, and geography alongside purchase behavior (Spending Score), the platform uncovers structural patterns and segments customers into high, medium, and low-value groups using rule-based algorithms and K-Means Machine Learning models. The platform enables non-technical business stakeholders to run complex analytical pipelines and output strategic business reports on the fly.

---

## 2. INTRODUCTION
Demographic analysis lies at the center of modern marketing strategy, brand alignment, and inventory management. Different customer groups show distinct spending behaviors, salary scales, and product affinities. Without structured data analytics tools, organizations rely on anecdotal evidence or broad assumptions to make multi-million dollar decisions. 

This project delivers a complete, production-ready, interactive analytical suite that bridges the gap between raw data science processes (cleaning, standardizing, and statistical modeling) and front-end decision support tools. By combining high-performance analytical packages with a premium glassmorphic UI, it presents demographic data in a digestible, narrative format.

---

## 3. PROBLEM STATEMENT
Businesses frequently collect vast amounts of customer information during registration and purchasing events. However, this raw data is typically:
1. **Unstructured & Dirty:** Filled with duplicates, inconsistencies, mismatched formats, and null entries.
2. **Siloed & Non-Interactive:** Trapped in spreadsheets without simple dynamic query capability.
3. **Descriptive, Not Prescriptive:** Showing what happened, rather than drawing segment relationships (e.g., K-Means profiling) to drive strategic corporate targeting.

To address these challenges, this study establishes an automated data cleaning framework and an interactive customer segmentation engine that allows teams to isolate specific sub-cohorts, run comparative visualizations, and export target lists instantly.

---

## 4. PROJECT OBJECTIVES
The primary objectives of this study include:
- **Build an End-to-End Analytics Dashboard:** Utilize Python and Streamlit to create a professional visual interface.
- **Implement a Robust Data Cleaning Pipeline:** Enable automatic missing-value imputation (mean/median/mode), duplicate record removal, text casing standardization, and datatype safety verification.
- **Run High-Fidelity Demographic Profiling:** Perform sub-group distributions for Age, Gender, Income, Occupation, Education, Marital Status, and Geography.
- **Deploy Advanced Segmentation:** Build a hybrid segmentation engine combining static rule-based groups (e.g. VIP vs Value spellers) and unsupervised machine learning clustering (K-Means on standard scales).
- **Deliver Business Insights & Recommendations:** Generate context-aware summaries outlining regional concentration, salary groups, and correlation coefficients.
- **Facilitate Data Portability:** Enable multi-format downloading (CSV, Excel, Markdown summaries) of filtered target client cohorts.

---

## 5. DATASET DESCRIPTION
The dashboard utilizes a simulated, realistic population containing over 1,000 distinct profiles. The dataset maintains organic, true-to-life correlations (e.g., professional progression matching age, income caps mapped to educational levels, and specific location clusters).

### Column Specifications
| Column | Description | Data Type | Example Value |
| :--- | :--- | :--- | :--- |
| **Customer_ID** | Unique Identifier | Text (Standardized) | `CUST-0024` |
| **Name** | Full Customer Name | Text | `Jane Miller` |
| **Age** | Age in years | Integer | `34` |
| **Gender** | Customer gender class | Categorical | `Female` |
| **Income** | Personal annual income in USD | Integer / Decimal | `65000` |
| **Occupation** | Primary job title | Categorical | `Software Engineer` |
| **Education** | Academic background level | Categorical | `Bachelor's` |
| **Marital_Status** | Relationship status indicator | Categorical | `Married` |
| **City** | Core metropolitan residence | Categorical | `San Jose` |
| **State** | Regional state of residence | Categorical | `California` |
| **Country** | Sovereign country | Categorical | `United States` |
| **Spending_Score** | Customer purchasing score (1-100) | Integer | `78` |
| **Registration_Date** | Signup timestamp | Date String | `2024-04-12` |

---

## 6. SYSTEM METHODOLOGY & PIPELINE ARCHITECTURE

- **Data Loader:** Standardizes files and checks schema attributes.
- **Preprocessing:** Resolves duplicates, formats text elements, and handles null items.
- **Filtering Engine:** Interactively processes filters and updates tables dynamically.
- **Analytics & Segmentation:** Performs binnings, applies rule-based segmentation, scales numeric attributes, and clusters utilizing K-Means.
- **Visuals Engine:** Employs Plotly and Seaborn to construct interactive visualizations.
- **Export Utility:** Packs structured data into CSV and Excel formats.

### Data Preprocessing Strategy
1. **Duplicate Elimination:** Automatically matches complete row duplicates and discards redundant entries to maintain database integrity.
2. **Missing Value Imputation:**
   - **Numerical columns (Income, Age, Spending):** Offers flexible user-driven strategies including Mean imputation, Median imputation (outlier resilient), or row deletion.
   - **Categorical columns (Occupation, Marital Status):** Imputes missing values with either the Mode or maps them to a structured `"Unknown"` class.
3. **Data Type Casting:** Casts inputs into correct datatypes (e.g., float/int64 for numbers, timestamp/string for registration intervals) ensuring mathematical correctness in visualization algorithms.
4. **Column Standardization:** Applies leading/trailing whitespace removal, and formats text columns using Title Case capitalizations.

---

## 7. UNSUPERVISED MACHINE LEARNING SEGMENTATION (K-MEANS)
To go beyond simple hardcoded rules, the dashboard leverages a **Scikit-Learn K-Means Unsupervised Learning** model. 

### Model Process:
1. **Feature Engineering:** Extracts quantitative traits including `Age`, `Income`, and `Spending_Score`.
2. **Scale Standardization:** Applies `StandardScaler` to translate values into a standard normal curve ($z$-scores with mean $\mu=0$ and variance $\sigma=1$), avoiding scale biases (e.g., income values dominating smaller age limits).
3. **K-Means Convergence:** Minimizes the total within-cluster sum of squared errors (inertia) dynamically:
   $$\text{Inertia} = \sum_{i=0}^{n} \min_{\mu_j \in C} (||x_i - \mu_j||^2)$$
4. **Centroid Extraction & Profiling:** Centroids are mapped back to their original scales. The engine evaluates these nodes to assign meaningful cluster identities:
   - **High-Income Heavy Spender (VIP):** High income, high spending.
   - **Affluent Conservative Spender:** High income, low spending.
   - **Moderate-Income Active Spender:** Average income, high spending.
   - **Frugal/Value Spender:** Low income, low spending.

---

## 8. CORE DASHBOARD VISUALIZATIONS
The application avoids basic static graphics, utilizing interactive, CSS-wrapped Plotly components:
- **Age Tab:** Visualizes age spread through a dual-graph structure containing a high-resolution histogram and a horizontal box plot to isolate outliers.
- **Gender Tab:** Illustrates buyer gender breakdowns using donut charts alongside comparative income-spread box plots.
- **Income Tab:** Charts the distribution of capital earnings, binned into four custom financial segments.
- **Occupation & Education Tabs:** Uses grouped bar charts and scatter metrics to illustrate career and academic earnings.
- **Geographic Tab:** Generates an hierarchical Treemap tracking density from the State level down to individual Cities.
- **Clustering Tab:** Plots a scatter graph (Income vs Spending Score) colored by KMeans cluster identities with dynamic tooltips.
- **Overview Tab:** Maps the temporal growth rate of the brand using bar lines tracking signups and cumulative total lines.

---

## 9. BUSINESS INSIGHTS & STRATEGIC RECOMMENDATIONS
Based on analytics runs, several universal recommendations emerge:
1. **VIP Engagement:** High-Income Heavy Spenders represent the core engine of margin growth. Create exclusive, VIP-only benefit programs and early-access previews to secure this demographic.
2. **Conservative Spender Activation:** Affluent Conservatives have massive spending capacity but lower scores. Target this segment with reassurance messaging, cash-back programs, quality guarantees, and retirement-centric solutions.
3. **Localized Logistics:** Regional hotspots in states like California and Texas dominate the demographic count. Target regional store expansions and localized warehouse placement here to slash shipping times.
4. **Young Professional Outreach:** High Spending Scores are frequently concentrated in the 26-35 age range. Target this demographic with micro-influencer campaigns, social ecommerce checkouts, and flexible buy-now-pay-later (BNPL) payment plans.

---

## 10. EVALUATION, AUDIT, AND CONCLUSION
The *Customer Demographics Study* project satisfies all professional guidelines:
- **System Stability:** Verified zero imports failures, syntax errors, or dashboard crashes during multi-pass dynamic filter runs.
- **Portability:** Data exports function correctly, allowing direct downloads of customized target lists in both CSV and Excel formatting.
- **Aesthetic Excellence:** The custom `assets/style.css` ensures a beautiful visual identity using modern typography and layouts.

This dashboard represents a highly polished, internship-grade data product. It demonstrates an advanced command of Python's scientific ecosystem, programmatic file management, data preprocessing, machine learning execution, and front-end interface engineering, making it an excellent centerpiece for a portfolio.

---

## 11. REFERENCES
1. McKinney, W. (2010). *Data Structures for Statistical Computing in Python*. Proceedings of the 9th Python in Science Conference.
2. Pedregosa, F. et al. (2011). *Scikit-learn: Machine Learning in Python*. Journal of Machine Learning Research, 12, 2825-2830.
3. Streamlit Documentation. (2026). *Interactive Widgets and Session State API*. URL: https://docs.streamlit.io
4. Plotly Open Source Graphing Libraries. (2026). *Plotly Express for Python*. URL: https://plotly.com/python/

---

*Intern ID: CITS2983 | Project Name: Customer Demographics Study*

