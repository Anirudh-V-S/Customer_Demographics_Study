import os
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_demographic_data(output_path, num_records=1200):
    np.random.seed(42)
    random.seed(42)
    
    # Pre-defined categories
    genders = ['Male', 'Female', 'Non-binary']
    gender_probs = [0.48, 0.49, 0.03]
    
    educations = ["High School", "Associate Degree", "Bachelor's", "Master's", "PhD"]
    education_probs = [0.15, 0.15, 0.45, 0.20, 0.05]
    
    marital_statuses = ['Single', 'Married', 'Divorced', 'Widowed']
    marital_probs = [0.35, 0.45, 0.15, 0.05]
    
    # State-City mapping
    locations = [
        {"City": "New York", "State": "New York", "Country": "United States"},
        {"City": "Los Angeles", "State": "California", "Country": "United States"},
        {"City": "Chicago", "State": "Illinois", "Country": "United States"},
        {"City": "Houston", "State": "Texas", "Country": "United States"},
        {"City": "Phoenix", "State": "Arizona", "Country": "United States"},
        {"City": "Philadelphia", "State": "Pennsylvania", "Country": "United States"},
        {"City": "San Antonio", "State": "Texas", "Country": "United States"},
        {"City": "San Diego", "State": "California", "Country": "United States"},
        {"City": "Dallas", "State": "Texas", "Country": "United States"},
        {"City": "San Jose", "State": "California", "Country": "United States"},
        {"City": "Austin", "State": "Texas", "Country": "United States"},
        {"City": "Jacksonville", "State": "Florida", "Country": "United States"},
        {"City": "San Francisco", "State": "California", "Country": "United States"},
        {"City": "Indianapolis", "State": "Indiana", "Country": "United States"},
        {"City": "Seattle", "State": "Washington", "Country": "United States"},
        {"City": "Denver", "State": "Colorado", "Country": "United States"},
        {"City": "Boston", "State": "Massachusetts", "Country": "United States"},
        {"City": "Miami", "State": "Florida", "Country": "United States"},
        {"City": "Atlanta", "State": "Georgia", "Country": "United States"},
        {"City": "Nashville", "State": "Tennessee", "Country": "United States"}
    ]
    
    occupations_by_edu = {
        "High School": ["Retail Associate", "Food Service worker", "Driver", "Construction Worker", "Freelancer", "Customer Service"],
        "Associate Degree": ["Technician", "Administrative Assistant", "Sales Representative", "Graphic Designer", "Nurse Aide"],
        "Bachelor's": ["Software Engineer", "Marketing Manager", "Accountant", "Financial Analyst", "Teacher", "HR Specialist", "Sales Manager"],
        "Master's": ["Senior Engineer", "Data Scientist", "Product Manager", "Management Consultant", "School Principal", "Research Analyst"],
        "PhD": ["Professor", "Principal Scientist", "Senior Researcher", "Medical Specialist", "Executive Director"]
    }
    
    # Realistic names pool
    first_names_male = ["James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph", "Thomas", "Charles", "Christopher", "Daniel", "Matthew", "Anthony", "Mark", "Donald", "Steven", "Paul", "Andrew", "Joshua", "Kenneth", "Kevin", "Brian", "George", "Edward", "Ronald", "Timothy", "Jason", "Jeffrey", "Ryan"]
    first_names_female = ["Mary", "Patricia", "Jennifer", "Linda", "Elizabeth", "Barbara", "Susan", "Jessica", "Sarah", "Karen", "Lisa", "Nancy", "Betty", "Sandra", "Margaret", "Ashley", "Kimberly", "Emily", "Donna", "Michelle", "Carol", "Amanda", "Dorothy", "Melissa", "Deborah", "Stephanie", "Rebecca", "Sharon", "Laura", "Cynthia"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"]
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        cust_id = f"CUST-{i+1:04d}"
        
        # Gender selection
        gender = np.random.choice(genders, p=gender_probs)
        
        # Name selection
        if gender == 'Male':
            first_name = random.choice(first_names_male)
        elif gender == 'Female':
            first_name = random.choice(first_names_female)
        else:
            first_name = random.choice(first_names_male + first_names_female)
        last_name = random.choice(last_names)
        name = f"{first_name} {last_name}"
        
        # Education and Age selection (some logical correlation)
        edu = np.random.choice(educations, p=education_probs)
        
        if edu == "High School":
            age = int(np.clip(np.random.normal(30, 10), 18, 70))
        elif edu == "Associate Degree":
            age = int(np.clip(np.random.normal(34, 11), 20, 72))
        elif edu == "Bachelor's":
            age = int(np.clip(np.random.normal(38, 12), 22, 75))
        elif edu == "Master's":
            age = int(np.clip(np.random.normal(42, 11), 24, 75))
        else: # PhD
            age = int(np.clip(np.random.normal(48, 10), 28, 80))
            
        # Occupation based on education
        occ_list = occupations_by_edu[edu]
        occupation = random.choice(occ_list)
        
        # Marital Status based on Age
        if age < 25:
            marital_probs_temp = [0.85, 0.13, 0.02, 0.00]
        elif age < 40:
            marital_probs_temp = [0.40, 0.50, 0.09, 0.01]
        elif age < 60:
            marital_probs_temp = [0.15, 0.65, 0.18, 0.02]
        else:
            marital_probs_temp = [0.08, 0.55, 0.22, 0.15]
            
        marital_status = np.random.choice(marital_statuses, p=marital_probs_temp)
        
        # Income generation (correlated with Age, Education and Occupation)
        base_income = {
            "High School": 32000,
            "Associate Degree": 45000,
            "Bachelor's": 65000,
            "Master's": 85000,
            "PhD": 110000
        }[edu]
        
        # Age modifier (income peaks in late 40s - early 50s)
        age_mod = -0.0012 * (age - 48)**2 + 1.2
        age_mod = max(0.6, age_mod)
        
        income = base_income * age_mod * np.random.uniform(0.75, 1.35)
        # Round income to nearest 100
        income = int(round(income, -2))
        
        # Spending Score (1 to 100)
        # Younger customers and customers with specific income ranges/marital status might spend more
        # Let's create an interesting pattern
        if age < 30:
            spending_base = 70
        elif age > 60:
            spending_base = 40
        else:
            spending_base = 52
            
        # Income effect (U-shaped or high income high spending, low income high spending)
        if income > 100000:
            spending_base += 15
        elif income < 40000:
            spending_base += 8
            
        spending_score = int(np.clip(spending_base + np.random.normal(0, 15), 1, 100))
        
        # Location selection
        loc = random.choice(locations)
        city = loc["City"]
        state = loc["State"]
        country = loc["Country"]
        
        # Registration Date (within the last 3 years)
        days_offset = random.randint(0, 365 * 3)
        reg_date = start_date + timedelta(days=days_offset)
        reg_date_str = reg_date.strftime("%Y-%m-%d")
        
        data.append({
            "Customer_ID": cust_id,
            "Name": name,
            "Age": age,
            "Gender": gender,
            "Income": income,
            "Occupation": occupation,
            "Education": edu,
            "Marital_Status": marital_status,
            "City": city,
            "State": state,
            "Country": country,
            "Spending_Score": spending_score,
            "Registration_Date": reg_date_str
        })
        
    df = pd.DataFrame(data)
    
    # Introduce a tiny amount of missing values and duplicates for cleaning demonstration (e.g. 1-2%)
    # Let's add 15 duplicate rows
    duplicates = df.sample(15, random_state=100)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Introduce some null values
    for col in ['Income', 'Occupation', 'Spending_Score', 'Marital_Status']:
        null_indices = df.sample(frac=0.015, random_state=42).index
        df.loc[null_indices, col] = np.nan
        
    # Ensure directory exists and save CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Dataset generated successfully at {output_path} with {len(df)} rows.")

if __name__ == "__main__":
    generate_demographic_data("d:\\CodTEchIT_INTERN\\Customer_Demographics_Study\\data\\customer_demographics.csv")
