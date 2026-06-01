import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from src.analytics import create_demographic_groups

# Cohesive Color Palette for Premium Look
THEME_COLORS = ['#636EFA', '#EF553B', '#00CC96', '#AB63FA', '#FFA15A', '#19D3F3', '#FF6692', '#B6E880', '#FF97FF', '#FECB52']
GRADIENT_MAP = px.colors.sequential.Tealgrn

def plot_age_distribution(df):
    """
    Plots an interactive histogram and distribution of customer age.
    """
    fig = px.histogram(
        df, 
        x="Age", 
        nbins=20, 
        marginal="box", # Adds a box plot on top
        title="<b>Customer Age Distribution & Box Plot</b>",
        labels={"Age": "Age (Years)", "count": "Number of Customers"},
        color_discrete_sequence=['#19D3F3'],
        template="plotly_white"
    )
    fig.update_layout(
        title_font_size=20,
        xaxis_title="Age (Years)",
        yaxis_title="Count",
        hovermode="x unified",
        bargap=0.05
    )
    return fig

def plot_age_group_distribution(df):
    """
    Plots a beautiful bar chart of Age Groups.
    """
    df_grouped = create_demographic_groups(df)
    age_counts = df_grouped['Age_Group'].value_counts().reset_index()
    age_counts.columns = ['Age Group', 'Count']
    # Sort order
    age_counts = age_counts.sort_values(by='Age Group')
    
    fig = px.bar(
        age_counts,
        x="Age Group",
        y="Count",
        color="Count",
        title="<b>Customers by Age Group</b>",
        labels={"Age Group": "Age Group", "Count": "Number of Customers"},
        color_continuous_scale=GRADIENT_MAP,
        template="plotly_white"
    )
    fig.update_layout(title_font_size=20, showlegend=False)
    return fig

def plot_gender_distribution(df, chart_type="donut"):
    """
    Plots a pie or donut chart for Gender Distribution.
    """
    gender_counts = df['Gender'].value_counts().reset_index()
    gender_counts.columns = ['Gender', 'Count']
    
    hole_val = 0.4 if chart_type == "donut" else 0.0
    title_text = "<b>Gender Breakdown (Donut Chart)</b>" if chart_type == "donut" else "<b>Gender Breakdown (Pie Chart)</b>"
    
    fig = px.pie(
        gender_counts, 
        values='Count', 
        names='Gender', 
        hole=hole_val,
        title=title_text,
        color_discrete_sequence=['#636EFA', '#FF6692', '#00CC96'],
        template="plotly_white"
    )
    fig.update_traces(textinfo='percent+label', pull=[0.05, 0.05, 0.05])
    fig.update_layout(title_font_size=20, legend_title_text='Gender')
    return fig

def plot_income_distribution(df):
    """
    Plots a histogram of Income.
    """
    fig = px.histogram(
        df, 
        x="Income", 
        nbins=25,
        title="<b>Annual Income Distribution ($ USD)</b>",
        labels={"Income": "Annual Income ($)"},
        color_discrete_sequence=['#00CC96'],
        template="plotly_white"
    )
    fig.update_layout(
        title_font_size=20,
        xaxis_title="Annual Income ($)",
        yaxis_title="Count",
        hovermode="x unified",
        bargap=0.05
    )
    return fig

def plot_income_box(df):
    """
    Plots a Box plot of Income by Gender to show spending power.
    """
    fig = px.box(
        df, 
        x="Gender", 
        y="Income", 
        color="Gender",
        title="<b>Income Spread by Gender</b>",
        labels={"Income": "Annual Income ($)"},
        color_discrete_sequence=['#636EFA', '#FF6692', '#00CC96'],
        template="plotly_white"
    )
    fig.update_layout(title_font_size=20)
    return fig

def plot_occupation_bar(df):
    """
    Plots a horizontal bar chart of customer Occupations.
    """
    occ_counts = df['Occupation'].value_counts().reset_index()
    occ_counts.columns = ['Occupation', 'Count']
    occ_counts = occ_counts.sort_values(by='Count', ascending=True)
    
    fig = px.bar(
        occ_counts, 
        y="Occupation", 
        x="Count", 
        orientation='h',
        color="Count",
        title="<b>Customer Breakdown by Occupation</b>",
        labels={"Count": "Number of Customers"},
        color_continuous_scale=GRADIENT_MAP,
        template="plotly_white"
    )
    fig.update_layout(title_font_size=20, height=500)
    return fig

def plot_education_bar(df):
    """
    Plots a bar chart of Education Levels.
    """
    edu_counts = df['Education'].value_counts().reset_index()
    edu_counts.columns = ['Education Level', 'Count']
    
    # Sort order logically
    edu_order = ["High School", "Associate Degree", "Bachelor's", "Master's", "PhD"]
    edu_counts['order'] = edu_counts['Education Level'].apply(lambda x: edu_order.index(x) if x in edu_order else 9)
    edu_counts = edu_counts.sort_values(by='order')
    
    fig = px.bar(
        edu_counts, 
        x="Education Level", 
        y="Count", 
        color="Education Level",
        title="<b>Customer Count by Education Level</b>",
        labels={"Count": "Number of Customers"},
        color_discrete_sequence=px.colors.qualitative.Pastel,
        template="plotly_white"
    )
    fig.update_layout(title_font_size=20, showlegend=False)
    return fig

def plot_marital_status_pie(df):
    """
    Plots a pie chart for Marital Status.
    """
    marital_counts = df['Marital_Status'].value_counts().reset_index()
    marital_counts.columns = ['Marital Status', 'Count']
    
    fig = px.pie(
        marital_counts, 
        values='Count', 
        names='Marital Status',
        title="<b>Marital Status Breakdown</b>",
        color_discrete_sequence=px.colors.qualitative.Safe,
        template="plotly_white"
    )
    fig.update_traces(textinfo='percent+label')
    fig.update_layout(title_font_size=20)
    return fig

def plot_location_bar(df, level="State"):
    """
    Plots a bar chart showing either City or State distribution.
    """
    loc_counts = df[level].value_counts().reset_index()
    loc_counts.columns = [level, 'Count']
    loc_counts = loc_counts.sort_values(by='Count', ascending=True)
    
    fig = px.bar(
        loc_counts, 
        y=level, 
        x="Count", 
        orientation='h',
        color="Count",
        title=f"<b>Customer Concentration by {level}</b>",
        labels={"Count": "Number of Customers"},
        color_continuous_scale='Viridis',
        template="plotly_white"
    )
    fig.update_layout(title_font_size=20, height=600 if level=="City" else 400)
    return fig

def plot_location_treemap(df):
    """
    Plots a gorgeous Treemap showing State and City hierarchy.
    """
    # Count rows by State and City
    loc_hier = df.groupby(['State', 'City']).size().reset_index(name='Count')
    
    fig = px.treemap(
        loc_hier, 
        path=['State', 'City'], 
        values='Count',
        color='Count',
        color_continuous_scale='Mint',
        title="<b>Geographic Customer Distribution Hierarchy (State → City)</b>",
        template="plotly_white"
    )
    fig.update_layout(title_font_size=20)
    return fig

def plot_segment_scatter(df, segment_col='Customer_Segment'):
    """
    Scatter plot to visualize customer segments based on Income and Spending Score.
    """
    fig = px.scatter(
        df, 
        x="Income", 
        y="Spending_Score", 
        color=segment_col,
        hover_data=["Customer_ID", "Name", "Age", "Occupation"],
        title="<b>Customer Segmentation (Income vs Spending Score)</b>",
        labels={"Income": "Annual Income ($)", "Spending_Score": "Spending Score (1-100)"},
        color_discrete_sequence=THEME_COLORS,
        template="plotly_white"
    )
    fig.update_traces(marker=dict(size=8, opacity=0.7, line=dict(width=0.5, color='DarkSlateGrey')))
    fig.update_layout(
        title_font_size=20, 
        xaxis_title="Annual Income ($)", 
        yaxis_title="Spending Score (1-100)"
    )
    return fig

def plot_segment_distribution(df, segment_col='Customer_Segment'):
    """
    Plots a donut chart representing distribution of segments.
    """
    counts = df[segment_col].value_counts().reset_index()
    counts.columns = ['Segment', 'Count']
    
    fig = px.pie(
        counts, 
        values='Count', 
        names='Segment', 
        hole=0.4,
        title=f"<b>Customer Distribution by Segment ({segment_col})</b>",
        color_discrete_sequence=THEME_COLORS,
        template="plotly_white"
    )
    fig.update_traces(textinfo='percent+label')
    fig.update_layout(title_font_size=20)
    return fig

def plot_correlation_heatmap(df):
    """
    Plots a correlation heatmap for numerical features using Seaborn in a Matplotlib fig.
    Streamlit can render Matplotlib figures using st.pyplot().
    """
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    # Filter out columns like ID if it got casted to number somehow
    numeric_cols = [c for c in numeric_cols if c not in ['Customer_ID', 'Cluster']]
    
    corr_matrix = df[numeric_cols].corr()
    
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(
        corr_matrix, 
        annot=True, 
        cmap='coolwarm', 
        fmt=".2f", 
        linewidths=0.5, 
        ax=ax,
        cbar_kws={'label': 'Correlation Coefficient'}
    )
    ax.set_title("Correlation Matrix Heatmap", fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    return fig

def plot_registration_trend(df):
    """
    Plots the registration trend of customers over time.
    """
    df_trend = df.copy()
    df_trend['Registration_Date'] = pd.to_datetime(df_trend['Registration_Date'])
    df_trend = df_trend.sort_values('Registration_Date')
    
    # Group by Month-Year
    df_trend['YearMonth'] = df_trend['Registration_Date'].dt.to_period('M').astype(str)
    monthly_registrations = df_trend.groupby('YearMonth').size().reset_index(name='Monthly Registrations')
    monthly_registrations['Cumulative Customers'] = monthly_registrations['Monthly Registrations'].cumsum()
    
    fig = go.Figure()
    
    # Monthly registration line
    fig.add_trace(go.Bar(
        x=monthly_registrations['YearMonth'],
        y=monthly_registrations['Monthly Registrations'],
        name='Monthly Signups',
        marker_color='#19D3F3',
        opacity=0.6
    ))
    
    # Cumulative registration line
    fig.add_trace(go.Scatter(
        x=monthly_registrations['YearMonth'],
        y=monthly_registrations['Cumulative Customers'],
        name='Total Customer Base',
        line=dict(color='#AB63FA', width=3),
        yaxis='y2'
    ))
    
    # Dual y-axis layout
    fig.update_layout(
        title="<b>Customer Growth Trend Over Time</b>",
        xaxis_title="Registration Period (Year-Month)",
        yaxis=dict(
            title=dict(
                text="Monthly Signups (Count)",
                font=dict(color="#19D3F3")
            ),
            tickfont=dict(color="#19D3F3")
        ),
        yaxis2=dict(
            title=dict(
                text="Total Customer Base (Cumulative)",
                font=dict(color="#AB63FA")
            ),
            tickfont=dict(color="#AB63FA"),
            overlaying='y',
            side='right'
        ),
        template="plotly_white",
        title_font_size=20,
        legend=dict(x=0.01, y=0.99, bgcolor='rgba(255,255,255,0.7)')
    )
    return fig
