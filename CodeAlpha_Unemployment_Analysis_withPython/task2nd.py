import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load BOTH datasets (CORRECT PATHS)
df1 = pd.read_csv(
    r"C:\code alpha\CodeAlpha_Unemployment_Analysis_withPython\Unemployment in India.csv"
)

df2 = pd.read_csv(
    r"C:\code alpha\CodeAlpha_Unemployment_Analysis_withPython\Unemployment_Rate_upto_11_2020.csv"
)

print(df1.head())
print(df2.head())

# Clean column names
df1.columns = df1.columns.str.strip()
df2.columns = df2.columns.str.strip()

# Rename column
df1.rename(columns={'Estimated Unemployment Rate (%)': 'Unemployment Rate'}, inplace=True)
df2.rename(columns={'Estimated Unemployment Rate (%)': 'Unemployment Rate'}, inplace=True)

# Convert Date
df1['Date'] = pd.to_datetime(df1['Date'])
df2['Date'] = pd.to_datetime(df2['Date'])

# Drop missing values
df1.dropna(inplace=True)
df2.dropna(inplace=True)

# Combine datasets
df = pd.concat([df1, df2], ignore_index=True)
df.sort_values('Date', inplace=True)

# Overall Trend
plt.plot(df['Date'], df['Unemployment Rate'])
plt.title("Unemployment Rate Trend in India")
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.show()

# Covid Analysis
df['Period'] = "Pre-Covid"
df.loc[df['Date'] >= "2020-03-01", 'Period'] = "Covid"

sns.boxplot(x='Period', y='Unemployment Rate', data=df)
plt.title("Covid-19 Impact on Unemployment")
plt.show()
