import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def run_eda_pipeline(input_file="cleaned_data.csv"):
    """
    Task 2: EDA & Business Intelligence (Steps 1 & 3)
    Calculates summary statistics and exports univariate/multivariate visualizations.
    """
    print("\n====================================================")
    print("   TASK 2: EXPLORATORY DATA ANALYSIS (EDA)")
    print("====================================================")

    # Load Cleaned Dataset
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: {input_file} not found. Please run your Task 1 pipeline first.")
        return

    # Ensure correct data types
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    
    # --------------------------------------------------------
    # STEP 1: DESCRIPTIVE STATISTICS & UNIVARIATE ANALYSIS
    # --------------------------------------------------------
    print("\n[Step 1/2] Computing Descriptive Statistics...")
    
    # Numerical Fields
    print("\n--- Numerical Summary Statistics ---")
    print(df[['Age', 'Quantity', 'Unit_Price', 'Total_Sales']].describe().T)
    
    # Categorical Fields (Value Counts & Mode)
    print("\n--- Categorical Summary Statistics ---")
    for col in ['Gender', 'City', 'Product', 'Category']:
        print(f"\nDistribution for column: '{col}'")
        print(df[col].value_counts())

    # Visualizing Distributions (Univariate)
    print("\nGenerating Distribution Plots...")
    
    # 1.1 Sales Distribution Histogram
    plt.figure(figsize=(9, 4.5))
    sns.histplot(df['Total_Sales'], kde=True, color='#1f77b4', bins=30)
    plt.title('Distribution of Total Sales Revenue', pad=15)
    plt.xlabel('Total Sales ($)')
    plt.ylabel('Frequency Density')
    plt.tight_layout()
    plt.savefig('sales_distribution.png', dpi=300)
    plt.close()

    # 1.2 Category Distribution Bar Chart
    plt.figure(figsize=(8, 4.5))
    sns.countplot(data=df, x='Category', palette='Set2', order=df['Category'].value_counts().index, hue='Category', legend=False)
    plt.title('Order Frequency Distribution by Product Category', pad=15)
    plt.xlabel('Category')
    plt.ylabel('Number of Orders')
    plt.tight_layout()
    plt.savefig('category_distribution.png', dpi=300)
    plt.close()

    # --------------------------------------------------------
    # STEP 3: MULTIVARIATE ANALYSIS & CORRELATION
    # --------------------------------------------------------
    print("\n[Step 2/2] Generating Multivariate Analysis & Correlations...")

    # 3.1 Age vs. Product Category Matrix (Boxplot Analysis)
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df, x='Category', y='Age', palette='Pastel1', hue='Category', legend=False)
    plt.title('Demographic Check: Age Group Variance Across Categories', pad=15)
    plt.xlabel('Product Category')
    plt.ylabel('Customer Age')
    plt.tight_layout()
    plt.savefig('age_vs_category_boxplot.png', dpi=300)
    plt.close()

    # 3.2 Correlation Heatmap (Numerical Variables)
    plt.figure(figsize=(7, 5))
    # Select numeric columns for proper correlation modeling
    numeric_df = df[['Age', 'Quantity', 'Unit_Price', 'Total_Sales']]
    corr_matrix = numeric_df.corr()
    
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5, vmin=-1, vmax=1)
    plt.title('Numerical Variables Correlation Heatmap Matrix', pad=15)
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png', dpi=300)
    plt.close()

    print("\n====================================================")
    print("      EDA GRAPH ASSETS SAVED SUCCESSFULLY")
    print("====================================================")
    print(" -> sales_distribution.png")
    print(" -> category_distribution.png")
    print(" -> age_vs_category_boxplot.png")
    print(" -> correlation_heatmap.png")

if __name__ == "__main__":
    run_eda_pipeline()