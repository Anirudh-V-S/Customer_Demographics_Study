import pandas as pd
import io
from src.analytics import create_demographic_groups

def apply_filters(df, filters):
    """
    Applies filters dynamically to the dataframe.
    filters: dict where keys are column names and values are selected values from st widgets.
    """
    filtered_df = df.copy()
    
    # 1. Categorical Filters
    categorical_filters = [
        ('Gender', 'gender'),
        ('Occupation', 'occupation'),
        ('Education', 'education'),
        ('Marital_Status', 'marital_status'),
        ('City', 'city'),
        ('State', 'state')
    ]
    
    for col, filter_key in categorical_filters:
        if filter_key in filters and filters[filter_key]:
            filtered_df = filtered_df[filtered_df[col].isin(filters[filter_key])]
            
    # 2. Segment Filter
    # Apply temporary groups for segmentation filters if needed
    if 'segment' in filters and filters['segment']:
        # If the df has Customer_Segment already, use it. Otherwise compute it.
        if 'Customer_Segment' in filtered_df.columns:
            filtered_df = filtered_df[filtered_df['Customer_Segment'].isin(filters['segment'])]
            
    if 'cluster_name' in filters and filters['cluster_name']:
        if 'Cluster_Name' in filtered_df.columns:
            filtered_df = filtered_df[filtered_df['Cluster_Name'].isin(filters['cluster_name'])]
            
    # 3. Numeric Slider Filters (Age, Income)
    if 'age_range' in filters and filters['age_range']:
        min_age, max_age = filters['age_range']
        filtered_df = filtered_df[(filtered_df['Age'] >= min_age) & (filtered_df['Age'] <= max_age)]
        
    if 'income_range' in filters and filters['income_range']:
        min_inc, max_inc = filters['income_range']
        filtered_df = filtered_df[(filtered_df['Income'] >= min_inc) & (filtered_df['Income'] <= max_inc)]
        
    if 'spending_range' in filters and filters['spending_range']:
        min_spend, max_spend = filters['spending_range']
        filtered_df = filtered_df[(filtered_df['Spending_Score'] >= min_spend) & (filtered_df['Spending_Score'] <= max_spend)]
        
    # 4. Search text functionality
    if 'search_query' in filters and filters['search_query']:
        query = filters['search_query'].strip().lower()
        if query:
            # Search in Name, Customer_ID, Occupation, Education
            filtered_df = filtered_df[
                filtered_df['Name'].astype(str).str.lower().str.contains(query) |
                filtered_df['Customer_ID'].astype(str).str.lower().str.contains(query) |
                filtered_df['Occupation'].astype(str).str.lower().str.contains(query) |
                filtered_df['Education'].astype(str).str.lower().str.contains(query)
            ]
            
    return filtered_df

def convert_df_to_csv(df):
    """
    Converts DataFrame to CSV string for downloading.
    """
    return df.to_csv(index=False).encode('utf-8')

def convert_df_to_excel(df):
    """
    Converts DataFrame to Excel bytes for downloading.
    """
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Customer Data')
    processed_data = output.getvalue()
    return processed_data

def generate_insights_summary_text(insights):
    """
    Generates a professional text report summarising the analytics findings.
    """
    report = f"""==================================================
CUSTOMER DEMOGRAPHICS STUDY - EXECUTIVE SUMMARY
==================================================
Report Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

1. AUDIENCE PROFILE & SCALE
- Total Sample Analyzed: {insights['total_customers']:,} Active Customers
- Gender Distribution:
  * Male: {insights['male_pct']:.1f}%
  * Female: {insights['female_pct']:.1f}%
  * Non-binary & Others: {100 - insights['male_pct'] - insights['female_pct']:.1f}%
- Average Age: {insights['avg_age']:.1f} Years
- Average Annual Income: ${insights['avg_income']:,.2f}
- Highest Personal Income Recorded: ${insights['max_income']:,.2f}

2. SPENDING & ENGAGEMENT BEHAVIOR
- Average Customer Spending Score: {insights['avg_spending_score']:.1f} / 100
- Top Spending Age Group: Segment '{insights['highest_spending_age_group']['group']}' (Avg Score: {insights['highest_spending_age_group']['value']:.1f})
- Top Spending Income Group: Segment '{insights['highest_spending_income_group']['group']}' (Avg Score: {insights['highest_spending_income_group']['value']:.1f})
- Gender-wise Spending Score:
"""
    for g, val in insights['gender_spending'].items():
        report += f"  * {g}: {val:.1f} / 100\n"
        
    report += f"""
3. CAREER & EDUCATION ANALYSIS
- Dominant Occupation: '{insights['largest_occupation_group']['occupation']}' ({insights['largest_occupation_group']['count']} customers, {insights['largest_occupation_group']['pct']:.1f}%)
- Highest Earning Profession: '{insights['highest_earning_occupation']['occupation']}' (Avg Income: ${insights['highest_earning_occupation']['income']:,.2f})
- Highest Earning Academic Class: '{insights['highest_earning_education']['education']}' (Avg Income: ${insights['highest_earning_education']['income']:,.2f})

4. GEOGRAPHIC CONCENTRATION
- Core Consumer Location: {insights['top_city']['city']} City, {insights['top_state']['state']} State
- Largest State Market: {insights['top_state']['state']} (representing {insights['top_state']['pct']:.1f}% of total user base)

5. KEY STATISTICAL INSIGHTS
- Correlation between Age & Spending: {insights['correlation_age_spending']:.3f} ({"Slight Positive" if insights['correlation_age_spending'] > 0.05 else "Slight Negative" if insights['correlation_age_spending'] < -0.05 else "Weak/No correlation"})
- Correlation between Income & Spending: {insights['correlation_income_spending']:.3f} ({"Slight Positive" if insights['correlation_income_spending'] > 0.05 else "Slight Negative" if insights['correlation_income_spending'] < -0.05 else "Weak/No correlation"})

==================================================
"""
    return report
