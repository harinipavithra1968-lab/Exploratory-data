import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# LOAD DATASET
# ==========================
file_path = "Dataset for Data Analytics (2).xlsx"

df = pd.read_excel(file_path)

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df.to_excel("Cleaned_Dataset.xlsx", index=False)
df['Date'] = df['Date'].dt.strftime('%d-%m-%Y')

print("=" * 50)
print("DATASET LOADED SUCCESSFULLY")
print("=" * 50)

# ==========================
# BASIC INFORMATION
# ==========================
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Info:")
print(df.info())

# ==========================
# MISSING VALUES
# ==========================
print("\nMissing Values:")
print(df.isnull().sum())

# ==========================
# DUPLICATE VALUES
# ==========================
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# ==========================
# UNIQUE VALUES
# ==========================
print("\nUnique Values Count:")
print(df.nunique())

# ==========================
# SUMMARY STATISTICS
# ==========================
print("\nSummary Statistics:")
print(df.describe(include='all'))

# ==========================
# DATE TO MONTH COLUMN
# ==========================
date_columns = df.select_dtypes(include=['datetime64[ns]']).columns

if len(date_columns) > 0:
    date_col = date_columns[0]

    df['Month'] = df[date_col].dt.month_name()

    month_position = df.columns.get_loc(date_col) + 1

    month_data = df.pop('Month')

    df.insert(month_position, 'Month', month_data)

    print("\nMonth column created successfully.")
else:
    print("\nNo Date column found.")

# ==========================
# HISTOGRAMS
# ==========================
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    plt.figure(figsize=(6,4))
    sns.histplot(df[col], kde=True)
    plt.title(f'Histogram - {col}')
    plt.show()

# ==========================
# BOXPLOTS (OUTLIERS)
# ==========================
for col in numeric_cols:
    plt.figure(figsize=(6,4))
    sns.boxplot(x=df[col])
    plt.title(f'Boxplot - {col}')
    plt.show()

# ==========================
# CORRELATION HEATMAP
# ==========================
if len(numeric_cols) > 1:
    plt.figure(figsize=(10,6))
    corr = df[numeric_cols].corr()

    sns.heatmap(
        corr,
        annot=True,
        cmap='coolwarm',
        fmt='.2f'
    )

    plt.title('Correlation Matrix')
    plt.show()

# ==========================
# SAVE CLEANED DATASET
# ==========================
output_file = "Cleaned_Dataset.xlsx"
df.to_excel(output_file, index=False)

print("\nCleaned dataset saved as:")
print(output_file)

print("\nEDA COMPLETED SUCCESSFULLY!")