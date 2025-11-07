# data_cleaning.py
# Sample script: loads CSV, drops NA, prints first rows
import pandas as pd

def main():
    df = pd.read_csv('sample_data.csv')
    df = df.dropna()
    print("Rows after dropping NA:", len(df))
    print(df.head())

if __name__ == "__main__":
    main()
