import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# Set page configurations
st.set_page_config(
    page_title="Customer Demographics Study - Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Style Import
def local_css(file_name):
    if os.path.exists(file_name):
        with open(file_name) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    else:
        # Fallback basic styles if file is missing
        st.markdown("""
        <style>
        .title-card { background: #1e3c72; padding: 2rem; color: white; border-radius: 10px; text-align: center; }
        .kpi-card { background: white; padding: 1rem; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); text-align: center; border: 1px solid #efefef; }
        .kpi-title { font-size: 0.8rem; color: gray; text-transform: uppercase; }
        .kpi-value { font-size: 1.5rem; font-weight: bold; }
        </style>
        """, unsafe_allow_html=True)

local_css("assets/style.css")

# Imports from src package
from src.data_loader import load_data, validate_dataset, get_missing_info, get_duplicate_info, get_summary_stats
from src.preprocessing import clean_data, generate_quality_metrics, detect_outliers_iqr
from src.analytics import create_demographic_groups, segment_customers_rules, segment_customers_kmeans, generate_business_insights
from src.visualizations import (
    plot_age_distribution, plot_age_group_distribution, plot_gender_distribution,
    plot_income_distribution, plot_income_box, plot_occupation_bar,
    plot_education_bar, plot_marital_status_pie, plot_location_bar,
    plot_location_treemap, plot_segment_scatter, plot_segment_distribution,
    plot_correlation_heatmap, plot_registration_trend
)
from src.helpers import apply_filters, convert_df_to_csv, convert_df_to_excel, generate_insights_summary_text

# Define Default Data Path
DEFAULT_DATA_PATH = "data/customer_demographics.csv"

# Session State Initialization
if 'df' not in st.session_state:
    st.session_state['df'] = None
if 'original_df' not in st.session_state:
    st.session_state['original_df'] = None
if 'is_cleaned' not in st.session_state:
    st.session_state['is_cleaned'] = False
if 'cleaning_report' not in st.session_state:
    st.session_state['cleaning_report'] = []

# Header Banner
st.markdown("""
<div class="title-card">
    <h1>Customer Demographics Study</h1>
    <p>Data Science & Analytics Internship Project — Portfolio Dashboard</p>
    <p style="font-size: 1.1rem; opacity: 0.95; margin-top: 0.5rem; font-weight: 600; letter-spacing: 0.5px;">Intern ID: CITS2983</p>
</div>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR -----------------
st.sidebar.markdown("## 📊 Project Control Center")
st.sidebar.info("👤 **Intern ID:** CITS2983  \n🎯 **Project:** Customer Demographics Study")

# File Upload Module
uploaded_file = st.sidebar.file_uploader("Upload Demographics Dataset (CSV)", type=["csv"])

# Reset / Default Load Button
load_default = st.sidebar.button("Load Preloaded Internship Dataset", type="primary")

# Load and validate dataset
@st.cache_data
def load_default_data():
    df, err = load_data(DEFAULT_DATA_PATH)
    if err:
        st.error(f"Error loading sample dataset: {err}")
        return None
    return df

# Main data controller
if uploaded_file is not None:
    df, err = load_data(uploaded_file)
    if err:
        st.sidebar.error(f"Failed to parse uploaded file: {err}")
    else:
        # Check validation
        validation = validate_dataset(df)
        if not validation["passed"]:
            st.sidebar.warning("⚠️ Schema Validation Warning!")
            st.sidebar.write(f"Missing Columns: {validation['missing_columns']}")
            st.sidebar.write(f"Incorrect Types: {validation['incorrect_types']}")
        else:
            st.sidebar.success("✅ Schema Validation Passed!")
            
        st.session_state['df'] = df
        st.session_state['original_df'] = df.copy()
        # Reset cleaning status for new uploads
        st.session_state['is_cleaned'] = False
        st.session_state['cleaning_report'] = []
elif load_default or st.session_state['df'] is None:
    df = load_default_data()
    if df is not None:
        st.session_state['df'] = df
        st.session_state['original_df'] = df.copy()
        st.session_state['is_cleaned'] = False
        st.session_state['cleaning_report'] = []

# Get working copies
df_working = st.session_state['df']
df_orig = st.session_state['original_df']

if df_working is not None:
    # Sidebar Segmentation Config
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎯 Machine Learning Segmentation")
    segment_type = st.sidebar.selectbox("Choose Segmentation Model", ["Rule-Based Categories", "K-Means ML Clustering"])
    
    n_clusters = 4
    if segment_type == "K-Means ML Clustering":
        n_clusters = st.sidebar.slider("Number of Clusters (K)", 2, 6, 4)

    # Process and append clusters to df_working dynamically
    # Use preprocessed columns to prevent NaN crash
    cleaned_temp, _ = clean_data(df_working, drop_duplicates=False, standardize=False)
    
    if segment_type == "Rule-Based Categories":
        df_analyzed = segment_customers_rules(cleaned_temp)
        segment_col = "Customer_Segment"
    else:
        df_analyzed, cluster_names = segment_customers_kmeans(cleaned_temp, n_clusters=n_clusters)
        segment_col = "Cluster_Name"

    # Sidebar Filter Module
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🔍 Interactive Filters")
    
    with st.sidebar.expander("Filter Criteria Options"):
        # Age Filter Slider
        min_age_df = int(df_analyzed['Age'].min()) if not df_analyzed['Age'].isnull().all() else 18
        max_age_df = int(df_analyzed['Age'].max()) if not df_analyzed['Age'].isnull().all() else 80
        age_range = st.slider("Age Range", min_age_df, max_age_df, (min_age_df, max_age_df))
        
        # Income Filter Slider
        min_inc_df = int(df_analyzed['Income'].min()) if not df_analyzed['Income'].isnull().all() else 0
        max_inc_df = int(df_analyzed['Income'].max()) if not df_analyzed['Income'].isnull().all() else 200000
        income_range = st.slider("Income Range ($)", min_inc_df, max_inc_df, (min_inc_df, max_inc_df), step=5000)
        
        # Spending Score Slider
        min_spend_df = int(df_analyzed['Spending_Score'].min()) if not df_analyzed['Spending_Score'].isnull().all() else 1
        max_spend_df = int(df_analyzed['Spending_Score'].max()) if not df_analyzed['Spending_Score'].isnull().all() else 100
        spending_range = st.slider("Spending Score", min_spend_df, max_spend_df, (min_spend_df, max_spend_df))
        
        # Categorical Multiselects
        gender_options = sorted(list(df_analyzed['Gender'].dropna().unique()))
        selected_genders = st.multiselect("Gender", gender_options)
        
        occupation_options = sorted(list(df_analyzed['Occupation'].dropna().unique()))
        selected_occupations = st.multiselect("Occupation", occupation_options)
        
        education_options = sorted(list(df_analyzed['Education'].dropna().unique()))
        selected_educations = st.multiselect("Education Level", education_options)
        
        marital_options = sorted(list(df_analyzed['Marital_Status'].dropna().unique()))
        selected_marital = st.multiselect("Marital Status", marital_options)
        
        state_options = sorted(list(df_analyzed['State'].dropna().unique()))
        selected_states = st.multiselect("State", state_options)
        
        city_options = sorted(list(df_analyzed['City'].dropna().unique()))
        selected_cities = st.multiselect("City", city_options)
        
        segment_options = sorted(list(df_analyzed[segment_col].dropna().unique()))
        selected_segments = st.multiselect("Customer Segment", segment_options)

    # Search Bar
    search_query = st.sidebar.text_input("🔍 Search Customers (ID, Name, Job)")

    # Prepare filter dict
    filters = {
        'age_range': age_range,
        'income_range': income_range,
        'spending_range': spending_range,
        'gender': selected_genders,
        'occupation': selected_occupations,
        'education': selected_educations,
        'marital_status': selected_marital,
        'state': selected_states,
        'city': selected_cities,
        'search_query': search_query
    }
    
    if segment_type == "Rule-Based Categories":
        filters['segment'] = selected_segments
    else:
        filters['cluster_name'] = selected_segments

    # Apply Filters
    df_filtered = apply_filters(df_analyzed, filters)

    # Sidebar Export Section
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📥 Export Analytical Deliverables")
    
    csv_data = convert_df_to_csv(df_filtered)
    st.sidebar.download_button(
        label="Download Filtered Data (CSV)",
        data=csv_data,
        file_name="filtered_customer_demographics.csv",
        mime="text/csv",
        use_container_width=True
    )
    
    try:
        excel_data = convert_df_to_excel(df_filtered)
        st.sidebar.download_button(
            label="Download Filtered Data (Excel)",
            data=excel_data,
            file_name="filtered_customer_demographics.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
    except Exception as e:
        st.sidebar.error(f"Excel Export error: {e}")

    # Generate insights for report download
    insights_data = generate_business_insights(df_filtered) if len(df_filtered) > 0 else None
    
    if insights_data:
        summary_report_text = generate_insights_summary_text(insights_data)
        st.sidebar.download_button(
            label="Download Analytics Summary Report (TXT)",
            data=summary_report_text,
            file_name="Customer_Demographics_Summary.txt",
            mime="text/plain",
            use_container_width=True
        )

    # ----------------- MAIN PAGES TABS -----------------
    tabs = st.tabs([
        "📊 Overview", 
        "📈 Age Analysis", 
        "⚧ Gender Analysis", 
        "💰 Income Analysis", 
        "💼 Occupation Analysis", 
        "🎓 Education Analysis", 
        "📍 Location Analysis", 
        "🎯 Customer Segmentation", 
        "💡 Business Insights", 
        "📁 Raw Data & Cleaning Control"
    ])
    
    # ----------------- TAB 1: OVERVIEW -----------------
    with tabs[0]:
        st.markdown("### 🚀 Demographic Overview & KPIs")
        
        # Display KPIs
        total_custs = len(df_filtered)
        if total_custs == 0:
            st.warning("No customers fit the selected filter criteria. Please clear or adjust filters in the sidebar.")
        else:
            avg_age = df_filtered['Age'].mean()
            avg_income = df_filtered['Income'].mean()
            max_income = df_filtered['Income'].max()
            avg_spend = df_filtered['Spending_Score'].mean()
            
            male_ratio = (df_filtered['Gender'] == 'Male').sum() / total_custs * 100
            female_ratio = (df_filtered['Gender'] == 'Female').sum() / total_custs * 100
            
            # Premium KPI Cards Row
            kpi_cols = st.columns(6)
            
            with kpi_cols[0]:
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">👥</div>
                    <div class="kpi-title">Total Customers</div>
                    <div class="kpi-value">{total_custs:,}</div>
                    <span class="metric-pill badge-blue">Cohort size</span>
                </div>
                """, unsafe_allow_html=True)
                
            with kpi_cols[1]:
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">⏳</div>
                    <div class="kpi-title">Average Age</div>
                    <div class="kpi-value">{avg_age:.1f} yr</div>
                    <span class="metric-pill badge-orange">Median: {df_filtered['Age'].median():.0f}</span>
                </div>
                """, unsafe_allow_html=True)
                
            with kpi_cols[2]:
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">💵</div>
                    <div class="kpi-title">Avg Income</div>
                    <div class="kpi-value">${avg_income/1000:.1f}K</div>
                    <span class="metric-pill badge-green">Salary standard</span>
                </div>
                """, unsafe_allow_html=True)
                
            with kpi_cols[3]:
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">🏆</div>
                    <div class="kpi-title">Highest Income</div>
                    <div class="kpi-value">${max_income/1000:.1f}K</div>
                    <span class="metric-pill badge-purple">Max Salary</span>
                </div>
                """, unsafe_allow_html=True)
                
            with kpi_cols[4]:
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">🛍️</div>
                    <div class="kpi-title">Avg Spend Score</div>
                    <div class="kpi-value">{avg_spend:.1f}/100</div>
                    <span class="metric-pill badge-pink">Engaged index</span>
                </div>
                """, unsafe_allow_html=True)
                
            with kpi_cols[5]:
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">⚖️</div>
                    <div class="kpi-title">Gender Ratio</div>
                    <div class="kpi-value">{male_ratio:.0f}% M | {female_ratio:.0f}% F</div>
                    <span class="metric-pill badge-blue">Balance ratio</span>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Interactive Trend
            col_trend_left, col_trend_right = st.columns([2, 1])
            
            with col_trend_left:
                st.plotly_chart(plot_registration_trend(df_filtered), use_container_width=True)
                
            with col_trend_right:
                st.markdown("#### ⚡ Quick Insights summary")
                
                # Check duplicates and missing values to show on overview
                q_orig = generate_quality_metrics(df_orig)
                q_curr = generate_quality_metrics(df_working)
                
                st.info(f"""
                **Dataset Quality Summary:**
                - **Raw Rows:** {q_orig['total_records']} | **Clean Rows:** {q_curr['total_records']}
                - **Missing Cells Detected:** {q_orig['total_missing_cells']} 
                - **Duplicate Records Removed:** {q_orig['duplicate_records']}
                
                *Use the **Raw Data & Cleaning Control** tab to toggle full preprocessing options dynamically!*
                """)
                
                # Add descriptive text in an elegant block
                st.markdown("""
                <div class="insight-card">
                    <div class="insight-card-title">📈 Professional Internship Study Context</div>
                    <div class="insight-card-text">
                        <b>Project Name:</b> Customer Demographics Study<br>
                        <b>Intern ID:</b> CITS2983<br>
                        <b>Project Type:</b> Data Analytics Internship Project<br><br>
                        This analytics dashboard simulates a real-world customer demographics study. 
                        It evaluates how specific attributes (Age, Occupation, Education, Income) drive 
                        Spending Scores to map lucrative buyer segments, assisting corporate strategies in product placement, 
                        pricing, and personalized demographic marketing.
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # ----------------- TAB 2: AGE ANALYSIS -----------------
    with tabs[1]:
        st.markdown("### 📈 Customer Age Distribution & Binned Analysis")
        if len(df_filtered) > 0:
            age_kpi_cols = st.columns(3)
            with age_kpi_cols[0]:
                st.metric("Youngest Customer Age", f"{int(df_filtered['Age'].min())} Years")
            with age_kpi_cols[1]:
                st.metric("Average Customer Age", f"{df_filtered['Age'].mean():.1f} Years")
            with age_kpi_cols[2]:
                st.metric("Oldest Customer Age", f"{int(df_filtered['Age'].max())} Years")
                
            age_plot_cols = st.columns(2)
            with age_plot_cols[0]:
                st.plotly_chart(plot_age_distribution(df_filtered), use_container_width=True)
            with age_plot_cols[1]:
                st.plotly_chart(plot_age_group_distribution(df_filtered), use_container_width=True)
                
            # Analytical Text
            st.markdown("""
            > **🎓 Age Analysis Highlights:**
            > - The distribution displays a healthy representation across core buying cohorts, peaking in the 26-45 age ranges, representing early-to-mid career professionals.
            > - The box plot displays outliers if present and highlights the distribution skewness.
            """)

    # ----------------- TAB 3: GENDER ANALYSIS -----------------
    with tabs[2]:
        st.markdown("### ⚧ Gender Cohort & Spending Dispersal")
        if len(df_filtered) > 0:
            gender_kpi_cols = st.columns(3)
            
            gen_counts = df_filtered['Gender'].value_counts()
            tot_g = len(df_filtered)
            
            with gender_kpi_cols[0]:
                st.metric("Male Customers Count", f"{gen_counts.get('Male', 0)} ({gen_counts.get('Male', 0)/tot_g*100:.1f}%)")
            with gender_kpi_cols[1]:
                st.metric("Female Customers Count", f"{gen_counts.get('Female', 0)} ({gen_counts.get('Female', 0)/tot_g*100:.1f}%)")
            with gender_kpi_cols[2]:
                st.metric("Non-binary / Other Count", f"{gen_counts.get('Non-binary', 0)} ({gen_counts.get('Non-binary', 0)/tot_g*100:.1f}%)")
                
            gender_plot_cols = st.columns(2)
            with gender_plot_cols[0]:
                st.plotly_chart(plot_gender_distribution(df_filtered, chart_type="donut"), use_container_width=True)
            with gender_plot_cols[1]:
                st.plotly_chart(plot_income_box(df_filtered), use_container_width=True)
                
            st.markdown("""
            > **📊 Gender Analytics Highlights:**
            > - Gender balance in demographics informs whether advertising campaigns should be generic or gender-tailored.
            > - The Income Spread box plot highlights whether income disparities exist across gender cohorts within your demographic dataset.
            """)

    # ----------------- TAB 4: INCOME ANALYSIS -----------------
    with tabs[3]:
        st.markdown("### 💰 Financial Capability & Income Spread")
        if len(df_filtered) > 0:
            income_kpi_cols = st.columns(3)
            with income_kpi_cols[0]:
                st.metric("Minimum Annual Income", f"${df_filtered['Income'].min():,.2f}")
            with income_kpi_cols[1]:
                st.metric("Average Annual Income", f"${df_filtered['Income'].mean():,.2f}")
            with income_kpi_cols[2]:
                st.metric("Maximum Annual Income", f"${df_filtered['Income'].max():,.2f}")
                
            income_plot_cols = st.columns(2)
            with income_plot_cols[0]:
                st.plotly_chart(plot_income_distribution(df_filtered), use_container_width=True)
            with income_plot_cols[1]:
                # Visualizing Income groups distribution
                df_grouped_inc = create_demographic_groups(df_filtered)
                inc_group_counts = df_grouped_inc['Income_Group'].value_counts().reset_index()
                inc_group_counts.columns = ['Income Group', 'Count']
                fig_inc_group = px.bar(
                    inc_group_counts,
                    x="Income Group",
                    y="Count",
                    color="Income Group",
                    title="<b>Customer Base by Income Cohorts</b>",
                    color_discrete_sequence=px.colors.sequential.Agsunset,
                    template="plotly_white"
                )
                st.plotly_chart(fig_inc_group, use_container_width=True)

    # ----------------- TAB 5: OCCUPATION ANALYSIS -----------------
    with tabs[4]:
        st.markdown("### 💼 Career Breakdown & Occupation Insights")
        if len(df_filtered) > 0:
            occ_plot_cols = st.columns([1, 1])
            with occ_plot_cols[0]:
                st.plotly_chart(plot_occupation_bar(df_filtered), use_container_width=True)
            with occ_plot_cols[1]:
                # Let's show avg spending score and income per occupation
                occ_stats = df_filtered.groupby('Occupation').agg({'Income': 'mean', 'Spending_Score': 'mean'}).reset_index()
                occ_stats = occ_stats.sort_values(by='Income', ascending=False)
                
                fig_occ_scatter = px.scatter(
                    occ_stats,
                    x="Income",
                    y="Spending_Score",
                    size="Spending_Score",
                    text="Occupation",
                    color="Spending_Score",
                    title="<b>Occupation-wise Avg Income vs Avg Spending Score</b>",
                    labels={"Income": "Avg Income ($)", "Spending_Score": "Avg Spending Score"},
                    color_continuous_scale="Jet",
                    template="plotly_white"
                )
                fig_occ_scatter.update_traces(textposition='top center')
                st.plotly_chart(fig_occ_scatter, use_container_width=True)

    # ----------------- TAB 6: EDUCATION ANALYSIS -----------------
    with tabs[5]:
        st.markdown("### 🎓 Academic Classification Analysis")
        if len(df_filtered) > 0:
            edu_plot_cols = st.columns(2)
            with edu_plot_cols[0]:
                st.plotly_chart(plot_education_bar(df_filtered), use_container_width=True)
            with edu_plot_cols[1]:
                fig_edu_box = px.box(
                    df_filtered, 
                    x="Education", 
                    y="Income", 
                    color="Education",
                    title="<b>Income Spread across Education Levels</b>",
                    color_discrete_sequence=px.colors.qualitative.Safe,
                    template="plotly_white"
                )
                st.plotly_chart(fig_edu_box, use_container_width=True)

    # ----------------- TAB 7: LOCATION ANALYSIS -----------------
    with tabs[6]:
        st.markdown("### 📍 Geographic & Regional Customer Demographics")
        if len(df_filtered) > 0:
            loc_tabs = st.tabs(["🗺️ Regional State/City Treemap", "📊 State Distribution", "🏢 City Distribution"])
            
            with loc_tabs[0]:
                st.plotly_chart(plot_location_treemap(df_filtered), use_container_width=True)
            with loc_tabs[1]:
                st.plotly_chart(plot_location_bar(df_filtered, level="State"), use_container_width=True)
            with loc_tabs[2]:
                st.plotly_chart(plot_location_bar(df_filtered, level="City"), use_container_width=True)

    # ----------------- TAB 8: CUSTOMER SEGMENTATION -----------------
    with tabs[7]:
        st.markdown("### 🎯 Professional Customer Segmentation Module")
        if len(df_filtered) > 0:
            st.markdown(f"Currently Showing: **{segment_type}** model results")
            
            seg_cols = st.columns([2, 1])
            with seg_cols[0]:
                st.plotly_chart(plot_segment_scatter(df_filtered, segment_col=segment_col), use_container_width=True)
            with seg_cols[1]:
                st.plotly_chart(plot_segment_distribution(df_filtered, segment_col=segment_col), use_container_width=True)
                
            st.markdown("#### 📋 Segment Profile Matrix")
            # Calculate segment centroids (mean age, mean income, mean spending score, and count)
            seg_matrix = df_filtered.groupby(segment_col).agg(
                Customer_Count=('Customer_ID', 'count'),
                Average_Age=('Age', 'mean'),
                Average_Income=('Income', 'mean'),
                Average_Spending_Score=('Spending_Score', 'mean')
            ).reset_index()
            
            # Format nicely
            seg_matrix['Average_Age'] = seg_matrix['Average_Age'].round(1)
            seg_matrix['Average_Income'] = seg_matrix['Average_Income'].apply(lambda x: f"${x:,.2f}")
            seg_matrix['Average_Spending_Score'] = seg_matrix['Average_Spending_Score'].round(1)
            
            st.dataframe(seg_matrix, use_container_width=True, hide_index=True)
            
            st.markdown("""
            **💡 Strategic Segmentation Takeaways:**
            - **High Value / VIPs:** Tailor high-end loyalty programs, priority access, and luxury products.
            - **Affluent Conservatives:** Focus on value-based premium items, retirement/financial safety messages.
            - **Moderate Income Actives:** Pitch attractive payment installments, flash discounts, and trend-focused marketing.
            - **Value Spenders:** Provide bulk discounts, coupon strategies, and budget-friendly choices.
            """)

    # ----------------- TAB 9: BUSINESS INSIGHTS -----------------
    with tabs[8]:
        st.markdown("### 💡 Business Insights & Data Science Recommendations")
        if len(df_filtered) > 0 and insights_data:
            # Layout in a grid of 4 cards
            insight_cols = st.columns(2)
            
            with insight_cols[0]:
                st.markdown(f"""
                <div class="insight-card" style="border-left-color: #636EFA;">
                    <div class="insight-card-title">🛍️ Dominant Spending Demographics</div>
                    <div class="insight-card-text">
                        The customer group with the highest spending score is the <b>{insights_data['highest_spending_age_group']['group']} age group</b> 
                        (Average Score: {insights_data['highest_spending_age_group']['value']:.1f}/100) 
                        and the <b>{insights_data['highest_spending_income_group']['group']} income cohort</b> 
                        (Average Score: {insights_data['highest_spending_income_group']['value']:.1f}/100).
                        <br><br>
                        <b>Strategic Recommendation:</b> Target this intersection with interactive marketing campaigns and 
                        curated trend launches.
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="insight-card" style="border-left-color: #00CC96;">
                    <div class="insight-card-title">💼 Career & Education Earning Power</div>
                    <div class="insight-card-text">
                        The highest average income is earned by <b>{insights_data['highest_earning_occupation']['occupation']}s</b> 
                        (Average Annual Income: ${insights_data['highest_earning_occupation']['income']:,.2f}) 
                        followed by customers with <b>{insights_data['highest_earning_education']['education']}</b> degrees 
                        (Average Annual Income: ${insights_data['highest_earning_education']['income']:,.2f}).
                        <br><br>
                        <b>Strategic Recommendation:</b> Promote high-tier credit products and premium subscriptions 
                        specifically targeting these elite professions.
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
            with insight_cols[1]:
                st.markdown(f"""
                <div class="insight-card" style="border-left-color: #AB63FA;">
                    <div class="insight-card-title">📍 Regional Growth Opportunities</div>
                    <div class="insight-card-text">
                        Customer density is concentrated heavily in <b>{insights_data['top_city']['city']} ({insights_data['top_state']['state']})</b> 
                        which represents <b>{insights_data['top_city']['pct']:.1f}%</b> of your entire customer list, and 
                        <b>{insights_data['top_state']['state']}</b> is your largest state market overall (<b>{insights_data['top_state']['pct']:.1f}%</b>).
                        <br><br>
                        <b>Strategic Recommendation:</b> Establish localized logistics nodes or physical stores in 
                        {insights_data['top_state']['state']} to minimize delivery lag and solidify brand loyalty.
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="insight-card" style="border-left-color: #FF6692;">
                    <div class="insight-card-title">⚖️ Gender and Spending Correlation</div>
                    <div class="insight-card-text">
                        The highest average spending score is recorded by <b>{insights_data['highest_spending_gender']}</b> customers 
                        (Score: {insights_data['gender_spending'].get(insights_data['highest_spending_gender'], 0.0):.1f}/100).
                        <br><br>
                        Correlation checks show that Age and Spending have a correlation of <b>{insights_data['correlation_age_spending']:.3f}</b>, 
                        while Income and Spending have a correlation of <b>{insights_data['correlation_income_spending']:.3f}</b>.
                        <br><br>
                        <b>Strategic Recommendation:</b> Since age is {"negatively" if insights_data['correlation_age_spending'] < 0 else "positively"} correlated with spending, adjust your communication tone accordingly to keep younger or older cohorts highly engaged.
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
            # Add Heatmap Plot
            st.markdown("#### 🔬 Numerical Statistical Correlations")
            heat_col_left, heat_col_right = st.columns([1, 1])
            with heat_col_left:
                st.pyplot(plot_correlation_heatmap(df_filtered))
            with heat_col_right:
                st.markdown("""
                **Correlation Matrix Analysis:**
                - A value close to **+1.0** indicates a strong positive relationship.
                - A value close to **-1.0** indicates a strong negative relationship.
                - A value close to **0.0** indicates no linear relationship.
                
                *Interpreting these insights allows you to make data-backed corporate marketing decisions instead of guessing customer behavior.*
                """)

    # ----------------- TAB 10: RAW DATA & CLEANING -----------------
    with tabs[9]:
        st.markdown("### 📁 Interactive Data Quality Control & Cleaning Center")
        
        # Grid of Current Quality Status
        quality_metrics = generate_quality_metrics(df_working)
        original_metrics = generate_quality_metrics(df_orig)
        
        q_cols = st.columns(4)
        with q_cols[0]:
            st.metric("Total Records Present", f"{quality_metrics['total_records']} rows")
        with q_cols[1]:
            st.metric("Missing Data Cells", f"{quality_metrics['total_missing_cells']} cells", f"Original: {original_metrics['total_missing_cells']}")
        with q_cols[2]:
            st.metric("Duplicate Rows", f"{quality_metrics['duplicate_records']} rows", f"Original: {original_metrics['duplicate_records']}")
        with q_cols[3]:
            st.metric("Cleaning Status", "CLEAN DATASET" if st.session_state['is_cleaned'] else "RAW / UNCLEAN DATASET")
            
        # Data Preprocessing Form
        st.markdown("#### ⚙️ Configure Cleaning Pipeline Strategy")
        
        clean_col1, clean_col2, clean_col3 = st.columns(3)
        with clean_col1:
            numeric_strategy = st.selectbox("Numerical Missing Values Strategy", ["median", "mean", "drop"])
        with clean_col2:
            categorical_strategy = st.selectbox("Categorical Missing Values Strategy", ["Unknown", "mode", "drop"])
        with clean_col3:
            drop_dups = st.checkbox("Automatically Drop Duplicate Records", value=True)
            
        run_clean_btn = st.button("🧼 Execute Cleaning Pipeline", type="primary", use_container_width=True)
        
        if run_clean_btn:
            with st.spinner("Processing data through cleaning pipeline..."):
                cleaned_df, logs = clean_data(
                    df_orig, 
                    fill_numeric=numeric_strategy, 
                    fill_categorical=categorical_strategy, 
                    drop_duplicates=drop_dups,
                    standardize=True
                )
                st.session_state['df'] = cleaned_df
                st.session_state['is_cleaned'] = True
                st.session_state['cleaning_report'] = logs
                st.success("🎉 Preprocessing & Cleaning pipeline completed successfully!")
                st.rerun()
                
        # Display logs if cleaned
        if st.session_state['is_cleaned'] and st.session_state['cleaning_report']:
            with st.expander("📝 Pipeline Cleaning Log Reports", expanded=True):
                for log in st.session_state['cleaning_report']:
                    st.write(f"- {log}")
                    
        # Explorer Table with Search & Download
        st.markdown("---")
        st.markdown("#### 🔍 Filtered & Preprocessed Data Explorer")
        st.dataframe(df_filtered, use_container_width=True)
else:
    st.info("👋 Welcome! Please upload a demographics study CSV file in the sidebar or click 'Load Preloaded Internship Dataset' to begin the analytics exploration.")
