**📈 Sales Prediction using Linear Regression (Advertising Dataset)**

**📌 Project Overview**



This project focuses on predicting sales based on advertising expenditure across different media platforms using Linear Regression in Python.



The goal is to understand how advertising spending on TV, Radio, and Newspaper affects product sales and to build a model that can predict future sales.



This project demonstrates a full regression-based machine learning workflow, suitable for BSc Data Science students and beginners.



📂 Dataset



File name: advertising.csv



Target Variable: Sales



Features Used:



TV – Advertising spend on TV



Radio – Advertising spend on Radio



Newspaper – Advertising spend on Newspaper



⚙️ Technologies \& Libraries Used



Python



Pandas



NumPy



Matplotlib



Seaborn



Scikit-learn



🔄 Project Workflow

1️⃣ Import Required Libraries



Libraries for data analysis, visualization, and model building are imported.



2️⃣ Load Dataset



The dataset is loaded using pandas.read\_csv().



3️⃣ Data Cleaning



Removed unnecessary index column (Unnamed: 0) if present



Checked for missing values



4️⃣ Exploratory Data Analysis (EDA)



Used a correlation heatmap to understand relationships between advertising platforms and sales



5️⃣ Feature Selection



Independent Variables (X):



TV



Radio



Newspaper



Dependent Variable (y):



Sales



6️⃣ Train-Test Split



80% data used for training



20% data used for testing



7️⃣ Model Training



Algorithm used: Linear Regression



Model trained using training data



8️⃣ Sales Prediction



Predicted sales values for test data



9️⃣ Model Evaluation



The model performance is evaluated using:



MAE (Mean Absolute Error)



MSE (Mean Squared Error)



RMSE (Root Mean Squared Error)



R² Score



🔟 Advertising Impact Analysis



Analyzed the impact coefficient of each advertising medium



Helps identify which platform influences sales the most



1️⃣1️⃣ Future Sales Prediction



Predicted sales for a hypothetical future advertising budget



1️⃣2️⃣ Visualization



Scatter plot showing Actual vs Predicted Sales



📊 Output Example



Displays regression evaluation metrics



Shows correlation heatmap



Prints advertising impact coefficients



Predicts future sales values

