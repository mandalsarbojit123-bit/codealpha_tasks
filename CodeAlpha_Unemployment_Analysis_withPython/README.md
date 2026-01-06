📉 **Unemployment Analysis in India using Python**



(Using Two Datasets)



📌 Project Overview



This project performs an in-depth analysis of unemployment trends in India using two different datasets.

The analysis focuses on:



Overall unemployment trends over time



Impact of Covid-19 on unemployment



Seasonal patterns in unemployment rates



By combining both datasets, this project provides a comprehensive and continuous view of unemployment before, during, and after the Covid-19 period.



This project is suitable for BSc Data Science students, beginners in data analysis, and internship submissions.



📂 Datasets Used



Unemployment in India.csv



Unemployment\_Rate\_upto\_11\_2020.csv



Common Features Used:



Date



Unemployment Rate (%) (renamed to Unemployment Rate)



⚙️ Technologies \& Libraries Used



Python



Pandas



Matplotlib



Seaborn



🔄 Project Workflow

1️⃣ Load Both Datasets



Both CSV files are loaded using pandas.read\_csv()



Initial preview of datasets is displayed



2️⃣ Data Cleaning



Performed on both datasets:



Removed extra spaces from column names



Renamed unemployment rate column for consistency



Converted Date column to datetime format



Removed missing values



3️⃣ Dataset Combination



Both cleaned datasets are merged using concatenation



Combined dataset is sorted by date for proper time-series analysis



4️⃣ Overall Unemployment Trend



Line plot showing overall unemployment rate trend in India



Helps visualize long-term changes



5️⃣ Covid-19 Impact Analysis



Data divided into three periods:



Pre-Covid



Covid



Post-Covid



Calculated average unemployment rate for each period



Used boxplot visualization to show Covid impact



6️⃣ Seasonal Trend Analysis



Extracted month from date



Calculated average unemployment rate for each month



Line plot used to identify seasonal employment patterns



7️⃣ Key Insights



Unemployment increased significantly during Covid-19



Combining datasets provides clearer comparison across time periods



Seasonal trends suggest variation in employment throughout the year



📊 Visualizations Included



Overall unemployment trend line graph



Covid-19 impact boxplot



Monthly seasonal trend line graph

