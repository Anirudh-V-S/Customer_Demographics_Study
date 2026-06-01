# Customer Demographics Study

Data Analytics Internship Project

Intern ID: CITS2983

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30.0%2B-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Intern ID](https://img.shields.io/badge/Intern%20ID-CITS2983-orange.svg)](#)

---

## 📋 Internship Information

- **Project Title:** Customer Demographics Study
- **Intern ID:** CITS2983
- **Project Type:** Data Analytics Internship Project
- **Project Name:** Customer Demographics Study

---


## 🚀 Live Demo & Visual Highlights

The dashboard features a curated dark-blue glassmorphic UI, responsive fluid grids, and custom CSS-rendered metric cards that offer an immediate premium feel.

> 📢 **Output Screenshots Checklist & Visual Flow:**
> - [ ] **Overview Tab:** Summary metrics, KPI cards, and dual-axis customer acquisition trend line.
> - [ ] **Age Analysis:** Distribution histogram with marginal box plots and binned bar charts.
> - [ ] **Gender Analysis:** Donut charts illustrating proportions and gender-wise income box plots.
> - [ ] **Financial Income Spread:** Capital group cohorts and salary distribution box plots.
> - [ ] **Career & Education:** horizontal occupation metrics and academic class earnings.
> - [ ] **Geographical Map:** Nested state-to-city customer concentration Treemaps.
> - [ ] **ML Segmentation:** Interactive scatter plots showing clusters and centroid tables.
> - [ ] **Business Insights:** High-level strategic recommendations card deck.
> - [ ] **Data Cleaning Control Room:** Imputation forms and automated pipeline log tracking.

---

## 🎯 Project Objectives

This system was engineered to solve three standard business pain points:
1. **Interactive Exploration:** Transition away from static spreadsheets to a dynamic dashboard where business managers can filter data across 9+ traits in real time.
2. **Automated Cleaning Pipeline:** Minimize structural friction by integrating automated duplicate removals, NaN imputations, text standardization, and outlier warnings.
3. **Advanced Customer Profiling:** Implement machine learning algorithms (K-Means Clustering) to discover buying groups based on quantitative behaviors rather than simple intuitions.

---

## 🛠️ Technology Stack & Dependencies

- **Core Infrastructure:** Python 3.8+
- **Interactive Framework:** Streamlit (UI components, session state, routing)
- **Data Wrangling:** Pandas & NumPy (matrix manipulation, indexing)
- **Advanced Modeling:** Scikit-Learn (StandardScale standardization, K-Means clustering)
- **Data Visualizations:** Plotly Express & Plotly Graph Objects (highly interactive HTML vectors)
- **Statistical Plots:** Seaborn & Matplotlib (correlation matrix heatmaps)
- **Data Formats & Exports:** OpenPyXL (Excel compression), standard CSV streams

---

## 📁 Repository Structure

```
Customer_Demographics_Study/
│
├── app.py                      # Core Streamlit application entry point
├── requirements.txt            # Project library dependencies list
├── README.md                   # Portfolio documentation guide
├── LICENSE                     # MIT open-source license
├── .gitignore                  # Python & Streamlit environment exclusions
│
├── data/
│   └── customer_demographics.csv  # Auto-generated realistic customer database
│
├── src/
│   ├── data_loader.py          # Data ingestion, schema validation, missing/duplicate checkers
│   ├── preprocessing.py         # Advanced cleaning pipelines, outlier check, casing standardizers
│   ├── analytics.py            # Variable binning, rule-based segmentation, K-Means ML models
│   ├── visualizations.py       # Beautiful, styled Plotly charts & Seaborn heatmaps
│   └── helpers.py              # Dynamic filters, converters (CSV/Excel), text reports generator
│
├── assets/
│   └── style.css               # Glassmorphic titles, KPI styling, custom typography
│
├── screenshots/                # Dashboard visual documentation folder
│
└── report/
    └── Project_Report.md       # Comprehensive Academic Evaluation Project Report
```

---

## 📊 Dataset Specifications

The application uses an organic, simulated demographics database of **1,200+ customer records** with complex real-world variables:
- **Demographics:** `Age`, `Gender`, `Marital_Status`, `Education`, `Occupation`
- **Geography:** `City`, `State`, `Country` (Realistic US cities mapped to their exact states)
- **Behavioral Metrics:** `Income` (correlated with age/education), `Spending_Score` (1-100 correlated with specific demographic segments)
- **Auditing Traits:** `Customer_ID`, `Name`, `Registration_Date`

---

## ⚙️ Installation & Running Locally

Follow these quick steps to set up the dashboard on your system:

### 1. Clone the repository
```bash
git clone https://github.com/your-username/Customer_Demographics_Study.git
cd Customer_Demographics_Study
```

### 2. Set up virtual environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install packages
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard
```bash
streamlit run app.py
```
The browser will automatically open the application at `http://localhost:8501/`.

---

## 💡 Executive Business Insights & Strategy

The dashboard isolates key indicators and outputs strategic action plans for marketing departments:
- **lucrative Buyer Cohort:** Identifying the highest spending intersection of binned income brackets and age ranges to target advertising budgets.
- **Academic & Career Earnings:** Mapped job categories (e.g. Software Engineers, Data Scientists) that command premium salary rates, aiding in tier-1 financial offer placements.
- **Geographic Node Optimization:** Aggregating regional densities to recommend physical branch networks and close-proximity delivery nodes (e.g., California/Texas hubs).
- **Correlation Coefficients:** Highlighting linear associations between age, income, and spending parameters to adapt marketing messaging.

---

## 📈 Future Enhancements

- [ ] **Real-time API Ingestion:** Integrate direct database query pipes (SQL, Snowflake, MongoDB).
- [ ] **Predictive Purchase Engines:** Build regression models to forecast individual client spending scores.
- [ ] **Cohort Retention Metrics:** Incorporate monthly churn tracking and customer lifetime value (CLV) estimations.
- [ ] **Auto-Optimized Cluster Selection:** Deploy the Elbow method or Silhouette score curves to auto-determine the optimal number of clusters ($K$).

---

## ✒️ Author Section

Developed with dedication for internship review and portfolio presentation:
- **Name:** Anirudh V S  
- **Intern ID:** CITS2983  
- **Role:** Data Science & Analytics Intern  
- **LinkedIn:** [linkedin.com/in/yourprofile](#)  
- **GitHub:** [github.com/yourusername](#)  
- **Project Domain:** Demographics Analysis, Business Intelligence, Machine Learning Segmentation

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

*Intern ID: CITS2983 | Project Name: Customer Demographics Study*

