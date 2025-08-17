# ==========================================================
# src/analysis.py
# ==========================================================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
MERGED_FILE = os.path.join(DATA_DIR, 'merged_data.csv')

def load_merged_data():
    """Load the merged dataset CSV."""
    if not os.path.exists(MERGED_FILE):
        raise FileNotFoundError(f"Merged file not found: {MERGED_FILE}")
    df = pd.read_csv(MERGED_FILE)
    return df

def plot_trends(df):
    """Plot climate and economic trends over time."""
    plt.figure(figsize=(14,7))
    columns_to_plot = ['AverageTemperature', 'CO2', 'Sea_Level', 'GDP', 'Population', 'Energy_Consumption']
    
    for col in columns_to_plot:
        if col in df.columns:
            plt.plot(df['Year'], df[col], label=col)
    
    plt.xlabel('Year')
    plt.ylabel('Values')
    plt.title('Global Climate and Economic Trends')
    plt.legend()
    plt.show()

def correlation_heatmap(df):
    """Show correlation heatmap of all numeric columns."""
    plt.figure(figsize=(12,8))
    sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap='coolwarm')
    plt.title("Correlation between variables")
    plt.show()

if __name__ == "__main__":
    data = load_merged_data()
    print("Merged data overview:\n", data.head())
    plot_trends(data)
    correlation_heatmap(data)
