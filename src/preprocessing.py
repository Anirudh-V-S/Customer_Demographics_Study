import pandas as pd
import numpy as np

def detect_outliers_iqr(df, column):
    """
    Detect outliers in a numeric column using the IQR method.
    Returns: lower_bound, upper_bound, number of outliers, outlier_indices
    """
    if column not in df.columns or not np.issubdtype(df[column].dtype, np.number):
        return None, None, 0, []
        
    non_null_data = df[column].dropna()
    if len(non_null_data) == 0:
        return 0, 0, 0, []
        
    q1 = non_null_data.quantile(0.25)
    q3 = non_null_data.quantile(0.75)
    iqr = q3 - q1
    
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return lower_bound, upper_bound, len(outliers), outliers.index.tolist()

def clean_data(df, fill_numeric='median', fill_categorical='Unknown', drop_duplicates=True, standardize=True):
    """
    Cleans the dataset and returns the clean DataFrame along with a detailed cleaning report.
    """
    cleaned_df = df.copy()
    report = []
    
    # 1. Remove Duplicates
    if drop_duplicates:
        initial_rows = len(cleaned_df)
        cleaned_df = cleaned_df.drop_duplicates()
        removed_dups = initial_rows - len(cleaned_df)
        if removed_dups > 0:
            report.append(f"Removed {removed_dups} duplicate records.")
        else:
            report.append("No duplicate records found to remove.")
            
    # 2. Standardize Columns (stripping whitespaces and proper casing)
    if standardize:
        text_cols = cleaned_df.select_dtypes(include=['object']).columns
        standardized_count = 0
        for col in text_cols:
            if col in ['Customer_ID', 'Registration_Date']:
                # Standardize Customer_ID and Registration_Date to uppercase/strip
                cleaned_df[col] = cleaned_df[col].astype(str).str.strip()
                if col == 'Registration_Date':
                    try:
                        cleaned_df[col] = pd.to_datetime(cleaned_df[col], errors='coerce').dt.strftime('%Y-%m-%d')
                    except:
                        pass
            elif col != 'Name': # Keep name as is but strip
                cleaned_df[col] = cleaned_df[col].astype(str).str.strip().str.title()
                # Replace 'Nan' string with actual numpy nan
                cleaned_df[col] = cleaned_df[col].replace({'Nan': np.nan, 'None': np.nan, '': np.nan})
                standardized_count += 1
        if standardized_count > 0:
            report.append(f"Standardized and trimmed text formatting in {standardized_count} categorical columns.")

    # 3. Handle Missing Values
    # We will track which columns have missing values before filling
    missing_cols_before = cleaned_df.isnull().sum()
    
    for col in cleaned_df.columns:
        if cleaned_df[col].isnull().sum() > 0:
            null_count = cleaned_df[col].isnull().sum()
            if np.issubdtype(cleaned_df[col].dtype, np.number):
                if fill_numeric == 'median':
                    fill_val = cleaned_df[col].median()
                    cleaned_df[col] = cleaned_df[col].fillna(fill_val)
                    report.append(f"Filled {null_count} missing values in numerical column '{col}' with median ({fill_val:.2f}).")
                elif fill_numeric == 'mean':
                    fill_val = cleaned_df[col].mean()
                    cleaned_df[col] = cleaned_df[col].fillna(fill_val)
                    report.append(f"Filled {null_count} missing values in numerical column '{col}' with mean ({fill_val:.2f}).")
                elif fill_numeric == 'drop':
                    cleaned_df = cleaned_df.dropna(subset=[col])
                    report.append(f"Dropped {null_count} rows with missing values in numerical column '{col}'.")
            else:
                if fill_categorical == 'mode':
                    fill_val = cleaned_df[col].mode()[0] if not cleaned_df[col].mode().empty else "Unknown"
                    cleaned_df[col] = cleaned_df[col].fillna(fill_val)
                    report.append(f"Filled {null_count} missing values in categorical column '{col}' with mode ('{fill_val}').")
                elif fill_categorical == 'Unknown':
                    cleaned_df[col] = cleaned_df[col].fillna('Unknown')
                    report.append(f"Filled {null_count} missing values in categorical column '{col}' with static value 'Unknown'.")
                elif fill_categorical == 'drop':
                    cleaned_df = cleaned_df.dropna(subset=[col])
                    report.append(f"Dropped {null_count} rows with missing values in categorical column '{col}'.")
                    
    # 4. Standardize Data Types
    for col in ['Age', 'Income', 'Spending_Score']:
        if col in cleaned_df.columns:
            try:
                # Fill remaining NaNs if any just in case
                cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
                # If column has integer values naturally, convert to Int64 (nullable int) or standard int
                if cleaned_df[col].isnull().sum() == 0:
                    cleaned_df[col] = cleaned_df[col].astype(int)
                else:
                    cleaned_df[col] = cleaned_df[col].astype('Int64')
            except Exception as e:
                report.append(f"Error casting data type for '{col}': {str(e)}")

    return cleaned_df, report

def generate_quality_metrics(df):
    """
    Generates high-level quality indicators for a data quality report.
    Returns: dict of stats.
    """
    total_cells = df.size
    total_missing = df.isnull().sum().sum()
    missing_pct = (total_missing / total_cells) * 100 if total_cells > 0 else 0
    duplicate_count = df.duplicated().sum()
    
    # Calculate outlier counts across numerical columns
    outliers_info = {}
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        _, _, count, _ = detect_outliers_iqr(df, col)
        outliers_info[col] = count
        
    return {
        "total_records": len(df),
        "total_columns": len(df.columns),
        "total_missing_cells": int(total_missing),
        "missing_percentage": float(round(missing_pct, 2)),
        "duplicate_records": int(duplicate_count),
        "outliers": outliers_info
    }
