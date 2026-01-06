🚗 **Car Price Prediction using Linear Regression**

📌 Project Overview



This project builds a Car Price Prediction model using Linear Regression in Python.

The model predicts the selling price of a car based on features such as car age, present price, kilometers driven, fuel type, seller type, transmission, and ownership details.



The project demonstrates the complete machine learning workflow, including:



Data loading



Data preprocessing



Feature engineering



Model training



Model evaluation



Visualization



Prediction on new data



📂 **Dataset**



File name: car data.csv



Source: Used for academic learning purposes



Target Variable: Selling\_Price



Key Features:



Car\_Name (removed during preprocessing)



Year (converted to Car Age)



Present\_Price



Kms\_Driven



Fuel\_Type



Seller\_Type



Transmission



Owner



⚙️ **Technologies \& Libraries Used**



Python



Pandas



NumPy



Matplotlib



Seaborn



Scikit-learn



🔄 Project Workflow

1️⃣ Import Libraries



All required libraries are imported for data handling, visualization, and model building.



2️⃣ **Load Dataset**



The dataset is loaded using pandas.read\_csv().



3️⃣ **Exploratory Data Analysis**



Display first 5 rows



Dataset information



Missing value check



4️⃣ **Feature Engineering**



Converted Year into Car\_Age



Removed Year and Car\_Name columns



5️⃣ **Encoding Categorical Variables**



Applied One-Hot Encoding using pd.get\_dummies()



6️⃣ **Feature \& Target Split**



X: Independent variables



y: Selling price



7️⃣ **Train-Test Split**



80% Training Data



20% Testing Data



8️⃣ **Model Training**



Algorithm used: Linear Regression



9️⃣ **Prediction**



Predicted selling prices on test data



🔟 **Model Evaluation**



The model performance is evaluated using:



MAE (Mean Absolute Error)



MSE (Mean Squared Error)



RMSE (Root Mean Squared Error)



R² Score



1️⃣1️⃣ **Visualization**



Scatter plot of Actual vs Predicted Selling Prices



1️⃣2️⃣ **Sample Prediction**



Predicted selling price for a sample car from the dataset



📊 **Output Example**



Displays prediction accuracy metrics



Shows visual comparison between actual and predicted prices



Outputs predicted price for a sample car

