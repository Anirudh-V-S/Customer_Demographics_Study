import pandas as pd
import numpy as np

def load_data(file_path_or_buffer):
    """
    Load CSV data into a pandas DataFrame.
    Can accept a file path (str) or a file-like object (uploaded file).
    """
    try:
        df = pd.read_csv(file_path_or_buffer)
        return df, None
    except Exception as e:
        return None, str(e)

def validate_dataset(df):
    """
    Validates if the dataset contains necessary columns for analysis.
    Returns a dictionary with validation status and messages.
    """
    required_cols = {
        'Customer_ID': ['object', 'int64'],
        'Name': ['object'],
        'Age': ['int64', 'float64'],
        'Gender': ['object'],
        'Income': ['int64', 'float64'],
        'Occupation': ['object'],
        'Education': ['object'],
        'Marital_Status': ['object'],
        'City': ['object'],
        'State': ['object'],
        'Country': ['object'],
        'Spending_Score': ['int64', 'float64'],
        'Registration_Date': ['object']
    }
    
    missing_cols = []
    incorrect_types = []
    
    for col, expected_types in required_cols.items():
        if col not in df.columns:
            missing_cols.append(col)
        else:
            col_type = str(df[col].dtype)
            # Relaxed type check: check if it matches general category
            type_ok = False
            for exp in expected_types:
                if exp in col_type or (exp == 'object' and col_type == 'category'):
                    type_ok = True
                    break
            if not type_ok:
                incorrect_types.append(f"{col} (Expected one of {expected_types}, got {col_type})")
                
    validation_passed = len(missing_cols) == 0
    
    return {
        "passed": validation_passed,
        "missing_columns": missing_cols,
        "incorrect_types": incorrect_types,
        "total_rows": len(df),
        "total_cols": len(df.columns)
    }

def get_missing_info(df):
    """
    Calculates missing values per column.
    """
    missing_counts = df.isnull().sum()
    missing_percentages = (df.isnull().sum() / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Missing Values': missing_counts,
        'Percentage (%)': missing_percentages.round(2)
    })
    return missing_df[missing_df['Missing Values'] > 0]

def get_duplicate_info(df):
    """
    Returns the number of duplicate records and the percentage.
    """
    duplicate_count = df.duplicated().sum()
    duplicate_percentage = (duplicate_count / len(df)) * 100
    return {
        "count": int(duplicate_count),
        "percentage": float(round(duplicate_percentage, 2))
    }

def get_summary_stats(df):
    """
    Returns descriptive statistics for numeric and categorical columns.
    """
    numeric_summary = df.describe().transpose()
    categorical_summary = df.describe(include=['object', 'category']).transpose() if len(df.select_dtypes(include=['object', 'category']).columns) > 0 else pd.DataFrame()
    return numeric_summary, categorical_summary
