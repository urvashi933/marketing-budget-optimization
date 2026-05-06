import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

# Ensure output directories exist
os.makedirs('images', exist_ok=True)
os.makedirs('outputs', exist_ok=True)

def main():
    print("="*50)
    print("PART 4: MARKETING BUDGET OPTIMIZATION")
    print("="*50)
    
    # ---------------------------------------------------------
    # 2. Data Understanding and Cleaning
    # ---------------------------------------------------------
    print("\n[Step 1] Loading and Cleaning Data...")
    dataset_path = 'dataset/part_4_marketing_budget_optimization.csv'
    
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset not found at {dataset_path}")
        return

    df = pd.read_csv(dataset_path)
    
    print("\nDataset Overview:")
    print(df.head())
    print("\nDataset Info:")
    print(df.info())
    
    print("\nChecking for missing values:")
    missing = df.isnull().sum()
    print(missing[missing > 0])
    
    # Fill missing values in SocialMedia_Spend with the median
    if 'SocialMedia_Spend' in df.columns:
        df['SocialMedia_Spend'] = df['SocialMedia_Spend'].fillna(df['SocialMedia_Spend'].median())
    
    print("\nChecking for duplicates:")
    duplicates = df.duplicated().sum()
    print(f"Number of duplicate rows: {duplicates}")
    df = df.drop_duplicates()
    
    # Identify outliers using IQR for the numeric columns
    numeric_cols = ['TV_Spend', 'Radio_Spend', 'SocialMedia_Spend', 'SearchAds_Spend', 'Influencer_Spend']
    print("\nChecking for outliers (using IQR)...")
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
        if not outliers.empty:
            print(f"  - {col}: {len(outliers)} outliers")
    
    # Summary statistics
    print("\nSummary Statistics after cleaning:")
    print(df.describe())
    
    # Save cleaned data
    df.to_csv('outputs/cleaned_marketing_data.csv', index=False)
    
    # ---------------------------------------------------------
    # 3. Exploratory Data Analysis
    # ---------------------------------------------------------
    print("\n[Step 2] Performing Exploratory Data Analysis...")
    
    # Set plot style
    sns.set_theme(style="whitegrid")
    
    # 3.1 Distribution of Sales Revenue
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Sales_Revenue'], kde=True, color='blue')
    plt.title('Distribution of Sales Revenue')
    plt.xlabel('Sales Revenue')
    plt.ylabel('Frequency')
    plt.savefig('images/sales_distribution.png')
    plt.close()
    
    # 3.2 Distribution of Marketing Spend Channels
    plt.figure(figsize=(12, 8))
    for i, col in enumerate(numeric_cols, 1):
        plt.subplot(2, 3, i)
        sns.histplot(df[col], kde=True)
        plt.title(f'Distribution of {col}')
        plt.xlabel(f'{col} Amount ($)')
        plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig('images/spend_distributions.png')
    plt.close()
    
    # 3.3 Scatter plots: Channel vs Sales
    plt.figure(figsize=(15, 10))
    for i, col in enumerate(numeric_cols, 1):
        plt.subplot(2, 3, i)
        sns.scatterplot(x=df[col], y=df['Sales_Revenue'], alpha=0.6)
        plt.title(f'{col} vs Sales')
        plt.xlabel(f'{col} Amount ($)')
        plt.ylabel('Sales Revenue ($)')
    plt.tight_layout()
    plt.savefig('images/scatter_channel_vs_sales.png')
    plt.close()
    
    # 3.4 Correlation Heatmap
    plt.figure(figsize=(8, 6))
    corr_matrix = df[numeric_cols + ['Sales_Revenue']].corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig('images/correlation_heatmap.png')
    plt.close()
    
    # ---------------------------------------------------------
    # 4. Model Building
    # ---------------------------------------------------------
    print("\n[Step 3] Building Multiple Linear Regression Model...")
    
    # Define features and target
    X = df[numeric_cols]
    y = df['Sales_Revenue']
    
    # Train-test split (80-20)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Save the model
    joblib.dump(model, 'outputs/regression_model.pkl')
    
    # ---------------------------------------------------------
    # 5. Model Evaluation
    # ---------------------------------------------------------
    print("\n[Step 4] Evaluating the Model...")
    y_pred = model.predict(X_test)
    
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Mean Absolute Error (MAE): {mae:.2f}")
    print(f"Mean Squared Error (MSE): {mse:.2f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
    print(f"R² Score: {r2:.4f}")
    
    # ---------------------------------------------------------
    # 6. Interpret Coefficients
    # ---------------------------------------------------------
    print("\n[Step 5] Interpreting Model Coefficients...")
    coefficients = pd.DataFrame({
        'Feature': numeric_cols,
        'Coefficient': model.coef_
    }).sort_values(by='Coefficient', ascending=False)
    
    print("\nModel Coefficients:")
    print(coefficients)
    
    # Plot coefficients
    plt.figure(figsize=(8, 5))
    sns.barplot(x='Coefficient', y='Feature', data=coefficients, palette='viridis')
    plt.title('Impact of Marketing Channels on Sales (Coefficients)')
    plt.xlabel('Coefficient Value (Revenue generated per $1 spend)')
    plt.ylabel('Marketing Channel')
    plt.tight_layout()
    plt.savefig('images/model_coefficients.png')
    plt.close()
    
    print("\nAnalysis Complete. Check 'images' and 'outputs' directories for results.")

if __name__ == "__main__":
    main()
