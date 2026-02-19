import pandas as pd
import requests
import json

def analyze_users():
    # 1. Load the data
    print("--- 1. Loading Data ---")
    url = "https://dummyjson.com/users?limit=100"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        users_data = data['users']
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

    df = pd.DataFrame(users_data)
    print(f"Successfully loaded {len(df)} records.\n")

    # 2. Basic Data Exploration
    print("--- 2. Basic Data Exploration ---")
    print(f"Shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    print("\nData Types:")
    print(df.dtypes)
    
    print("\nMissing Values per Column:")
    print(df.isnull().sum()[df.isnull().sum() > 0]) # Show only columns with missing values
    
    try:
        print(f"\nDuplicate Rows: {df.astype(str).duplicated().sum()}")
    except Exception as e:
        print(f"\nCould not check for duplicate rows: {e}")

    
    print("\nSummary Statistics (Numeric):")
    print(df.describe())
    
    # Value Counts for categorical columns
    categorical_cols = ['gender', 'bloodGroup', 'eyeColor', 'role']
    for col in categorical_cols:
        if col in df.columns:
            print(f"\nValue Counts for '{col}':")
            print(df[col].value_counts())

    # 3. Data Cleaning / Preparation
    print("\n--- 3. Data Cleaning / Preparation ---")
    
    # Extract country from address
    if 'address' in df.columns:
        print("Extracting 'country' from 'address' column...")
        # valid json or dict check isn't strictly needed if pandas loaded usage correctly from json response, 
        # it should be a dict or similar structure.
        def extract_country(addr):
            if isinstance(addr, dict):
                return addr.get('country')
            return None
        
        df['country'] = df['address'].apply(extract_country)
        print("\nValue Counts for 'country':")
        print(df['country'].value_counts())
    
    # Handle missing values in age, height, weight
    for col in ['age', 'height', 'weight']:
        if col in df.columns:
            if df[col].isnull().sum() > 0:
                mean_val = df[col].mean()
                df[col] = df[col].fillna(mean_val)
                print(f"Filled missing values in '{col}' with mean: {mean_val:.2f}")
            else:
                print(f"No missing values in '{col}', skipping imputation.")

    # 4. Detailed Statistical Analysis
    print("\n--- 4. Detailed Statistical Analysis ---")
    
    # 1. Average age of users
    avg_age = df['age'].mean()
    print(f"1. Average Age of Users: {avg_age:.2f}")
    
    # 2. Average age by gender
    avg_age_gender = df.groupby('gender')['age'].mean()
    print("\n2. Average Age by Gender:")
    print(avg_age_gender)
    
    # 3. Number of users per gender
    gender_counts = df['gender'].value_counts()
    print("\n3. Number of Users per Gender:")
    print(gender_counts)
    
    # 4. Top 10 cities with most users
    # We need to extract city from address first
    if 'address' in df.columns:
        def extract_city(addr):
             if isinstance(addr, dict):
                return addr.get('city')
             return None
        df['city'] = df['address'].apply(extract_city)
        top_10_cities = df['city'].value_counts().head(10)
        print("\n4. Top 10 Cities with Most Users:")
        print(top_10_cities)
        
    # 5. Average height and weight overall
    avg_height = df['height'].mean()
    avg_weight = df['weight'].mean()
    print(f"\n5. Average Height: {avg_height:.2f} cm")
    print(f"   Average Weight: {avg_weight:.2f} kg")
    
    # 6. Relationship between age and height/weight
    corr_age_height = df['age'].corr(df['height'])
    corr_age_weight = df['age'].corr(df['weight'])
    print("\n6. Correlations:")
    print(f"   Age vs Height: {corr_age_height:.2f}")
    print(f"   Age vs Weight: {corr_age_weight:.2f}")
    
    # 5. Visualizations
    print("\n--- 5. Generating Visualizations ---")
    import seaborn as sns
    import matplotlib.pyplot as plt
    import os
    
    # Create plots directory
    if not os.path.exists('plots'):
        os.makedirs('plots')
        
    sns.set_theme(style="whitegrid")
    
    # Plot 1: Users by Gender (Countplot)
    plt.figure(figsize=(8, 6))
    sns.countplot(data=df, x='gender', hue='gender', palette='pastel', legend=False)
    plt.title('Number of Users by Gender')
    save_path = 'plots/1_users_by_gender.png'
    plt.savefig(save_path)
    print(f"Saved: {save_path}")
    
    # Plot 2: Age Distribution by Gender (Boxplot)
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x='gender', y='age', hue='gender', palette='pastel', legend=False)
    plt.title('Age Distribution by Gender')
    save_path = 'plots/2_age_distribution_by_gender.png'
    plt.savefig(save_path)
    print(f"Saved: {save_path}")
    
    # Plot 3: Top 10 Cities (Barplot)
    if 'city' in df.columns:
        plt.figure(figsize=(12, 6))
        sns.barplot(x=top_10_cities.values, y=top_10_cities.index, hue=top_10_cities.index, palette='viridis', legend=False)
        plt.title('Top 10 Cities by User Count')
        plt.xlabel('Number of Users')
        plt.tight_layout()
        save_path = 'plots/3_top_10_cities.png'
        plt.savefig(save_path)
        print(f"Saved: {save_path}")

    # Plot 4: Age vs Height (Scatterplot)
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=df, x='age', y='height', hue='gender', style='gender')
    plt.title('Age vs Height')
    save_path = 'plots/4_age_vs_height.png'
    plt.savefig(save_path)
    print(f"Saved: {save_path}")

    # Plot 5: Age vs Weight (Scatterplot)
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=df, x='age', y='weight', hue='gender', style='gender')
    plt.title('Age vs Weight')
    save_path = 'plots/5_age_vs_weight.png'
    plt.savefig(save_path)
    print(f"Saved: {save_path}")
    
    # Plot 6: Height vs Weight (Jointplot - Extra)
    p = sns.jointplot(data=df, x='height', y='weight', hue='gender', kind='kde')
    p.fig.suptitle('Height vs Weight Density')
    p.fig.subplots_adjust(top=0.95) 
    save_path = 'plots/6_height_vs_weight_joint.png'
    p.savefig(save_path)
    print(f"Saved: {save_path}")

    print(f"\nAll visualizations successfully saved to '{os.path.abspath('plots')}'")
    print("Opening interactive plots...")
    plt.show()

    # 6. Terminal Visualizations (plotext) - DISABLED as per user request
    # print("\n--- 6. Terminal Visualizations ---")
    # import plotext as plt_term
    # ... (code removed/commented)

    print("\n--- Analysis Script Complete ---")

if __name__ == "__main__":
    analyze_users()
