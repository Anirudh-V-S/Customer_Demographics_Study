import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def create_demographic_groups(df):
    """
    Creates bins and categorical groupings for age, income, and spending score.
    Returns: DataFrame with added columns.
    """
    temp_df = df.copy()
    
    # 1. Age Grouping
    age_bins = [0, 25, 35, 45, 55, 65, 120]
    age_labels = ['18-25', '26-35', '36-45', '46-55', '56-65', '66+']
    temp_df['Age_Group'] = pd.cut(temp_df['Age'], bins=age_bins, labels=age_labels, right=False)
    
    # 2. Income Grouping
    income_bins = [0, 40000, 75000, 110000, np.inf]
    income_labels = ['Low Income (<$40K)', 'Medium Income ($40K-$75K)', 'High Income ($75K-$110K)', 'Very High Income (>$110K)']
    temp_df['Income_Group'] = pd.cut(temp_df['Income'], bins=income_bins, labels=income_labels, right=False)
    
    # 3. Spending Grouping
    spending_bins = [0, 30, 70, 101]
    spending_labels = ['Low Spender (<30)', 'Medium Spender (30-70)', 'High Spender (>70)']
    temp_df['Spending_Group'] = pd.cut(temp_df['Spending_Score'], bins=spending_bins, labels=spending_labels, right=False)
    
    return temp_df

def segment_customers_rules(df):
    """
    Performs Rule-Based Customer Segmentation based on Income and Spending Score.
    Categories: High-Value, Medium-Value, Low-Value
    """
    temp_df = create_demographic_groups(df)
    
    conditions = [
        (temp_df['Income'] >= 80000) & (temp_df['Spending_Score'] >= 60),  # High Value (High Income, High Spending)
        (temp_df['Income'] < 45000) & (temp_df['Spending_Score'] < 40),    # Low Value (Low Income, Low Spending)
    ]
    choices = ['High Value Customer', 'Low Value Customer']
    
    # default to Medium Value
    temp_df['Customer_Segment'] = np.select(conditions, choices, default='Medium Value Customer')
    return temp_df

def segment_customers_kmeans(df, n_clusters=4):
    """
    Performs Machine Learning Customer Segmentation using K-Means.
    Features used: Age, Income, Spending_Score.
    Standardizes features, fits KMeans, and returns df with 'Cluster' label and details.
    """
    temp_df = df.copy()
    
    # Drop rows with NaN for clustering (though preprocessed data shouldn't have any)
    clustering_cols = ['Age', 'Income', 'Spending_Score']
    clean_cluster_data = temp_df[clustering_cols].dropna()
    
    if len(clean_cluster_data) < n_clusters:
        # Graceful fallback if too few records
        temp_df['Cluster'] = 0
        temp_df['Cluster_Name'] = 'Standard Customer'
        return temp_df, None
        
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(clean_cluster_data)
    
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(scaled_features)
    
    # Assign clusters back to dataframe
    # Use index map to avoid alignment issues in case of dropped rows
    cluster_series = pd.Series(clusters, index=clean_cluster_data.index)
    temp_df['Cluster'] = temp_df.index.map(cluster_series)
    # Fill remaining NaNs if any with a default cluster
    temp_df['Cluster'] = temp_df['Cluster'].fillna(-1).astype(int)
    
    # Map clusters to descriptive names based on centroids
    centroids = scaler.inverse_transform(kmeans.cluster_centers_)
    centroid_df = pd.DataFrame(centroids, columns=clustering_cols)
    
    # Generate names dynamically
    # Cluster characteristics
    cluster_names = {}
    for i in range(n_clusters):
        row = centroid_df.iloc[i]
        age_c, inc_c, spend_c = row['Age'], row['Income'], row['Spending_Score']
        
        # Heuristics for naming
        if inc_c >= df['Income'].median() and spend_c >= df['Spending_Score'].median():
            cluster_names[i] = "High-Income Heavy Spender (VIP)"
        elif inc_c >= df['Income'].median() and spend_c < df['Spending_Score'].median():
            cluster_names[i] = "Affluent Conservative Spender"
        elif inc_c < df['Income'].median() and spend_c >= df['Spending_Score'].median():
            cluster_names[i] = "Moderate-Income Active Spender"
        else:
            cluster_names[i] = "Frugal/Value Spender"
            
    # Handle overlap/duplicate names by making them unique
    unique_names = {}
    seen = {}
    for idx, name in cluster_names.items():
        if name in seen:
            seen[name] += 1
            unique_names[idx] = f"{name} {seen[name]}"
        else:
            seen[name] = 1
            unique_names[idx] = name
            
    temp_df['Cluster_Name'] = temp_df['Cluster'].map(unique_names).fillna("Unclassified")
    
    return temp_df, unique_names

def generate_business_insights(df):
    """
    Computes key business insights from the dataset.
    Returns: Dictionary of metrics and text insights.
    """
    df_grouped = create_demographic_groups(df)
    
    insights = {}
    
    # 1. Total KPI Metrics
    insights['total_customers'] = len(df)
    insights['avg_age'] = float(df['Age'].mean())
    insights['avg_income'] = float(df['Income'].mean())
    insights['max_income'] = float(df['Income'].max())
    insights['avg_spending_score'] = float(df['Spending_Score'].mean())
    
    gender_counts = df['Gender'].value_counts(normalize=True) * 100
    insights['male_pct'] = float(gender_counts.get('Male', 0))
    insights['female_pct'] = float(gender_counts.get('Female', 0))
    
    # 2. Age-wise insights
    age_spend = df_grouped.groupby('Age_Group', observed=False)['Spending_Score'].mean()
    insights['highest_spending_age_group'] = {
        "group": age_spend.idxmax(),
        "value": float(age_spend.max())
    }
    
    # 3. Income-wise insights
    inc_spend = df_grouped.groupby('Income_Group', observed=False)['Spending_Score'].mean()
    insights['highest_spending_income_group'] = {
        "group": inc_spend.idxmax(),
        "value": float(inc_spend.max())
    }
    
    # 4. Gender-wise spending analysis
    gender_spend = df.groupby('Gender')['Spending_Score'].mean()
    insights['gender_spending'] = gender_spend.to_dict()
    insights['highest_spending_gender'] = gender_spend.idxmax()
    
    # 5. Occupation trends
    occ_count = df['Occupation'].value_counts()
    insights['largest_occupation_group'] = {
        "occupation": occ_count.idxmax(),
        "count": int(occ_count.max()),
        "pct": float((occ_count.max() / len(df)) * 100)
    }
    
    occ_income = df.groupby('Occupation')['Income'].mean()
    insights['highest_earning_occupation'] = {
        "occupation": occ_income.idxmax(),
        "income": float(occ_income.max())
    }
    
    # 6. Education-wise trends
    edu_income = df.groupby('Education')['Income'].mean()
    insights['highest_earning_education'] = {
        "education": edu_income.idxmax(),
        "income": float(edu_income.max())
    }
    
    # 7. Location-wise concentration
    city_count = df['City'].value_counts()
    insights['top_city'] = {
        "city": city_count.idxmax(),
        "count": int(city_count.max()),
        "pct": float((city_count.max() / len(df)) * 100)
    }
    
    state_count = df['State'].value_counts()
    insights['top_state'] = {
        "state": state_count.idxmax(),
        "count": int(state_count.max()),
        "pct": float((state_count.max() / len(df)) * 100)
    }
    
    # 8. Spending Behavior correlation
    insights['correlation_age_spending'] = float(df['Age'].corr(df['Spending_Score']))
    insights['correlation_income_spending'] = float(df['Income'].corr(df['Spending_Score']))
    
    return insights
