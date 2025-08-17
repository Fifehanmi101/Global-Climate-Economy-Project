# ==========================================================
# main.py
# ==========================================================
import os
from src.data_loader import load_csv
from src.analysis import load_merged_data, plot_trends, correlation_heatmap
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def merge_datasets():
    """Merge all CSV datasets on 'Year'."""
    datasets = ['global_temp.csv', 'co2_levels.csv', 'sea_level.csv',
                'gdp.csv', 'population.csv', 'energy.csv']
    
    dfs = []
    for file in datasets:
        file_path = os.path.join(DATA_DIR, file)
        df = load_csv(file_path)
        if df is not None and 'Year' in df.columns:
            df['Year'] = df['Year'].astype(int)
            dfs.append(df)
    
    merged_df = dfs[0]
    for df in dfs[1:]:
        merged_df = pd.merge(merged_df, df, on='Year', how='outer')
    
    merged_file_path = os.path.join(DATA_DIR, 'merged_data.csv')
    merged_df.to_csv(merged_file_path, index=False)
    print(f"Merged data saved to {merged_file_path}")
    return merged_df

def main():
    print("Merging datasets...")
    merged_df = merge_datasets()
    print("Running analysis...")
    plot_trends(merged_df)
    correlation_heatmap(merged_df)

if __name__ == "__main__":
    main()
