**Iris Flower Classification using K-Nearest Neighbors (KNN)**

📌 Project Overview



This project implements a machine learning classification model using the K-Nearest Neighbors (KNN) algorithm to classify Iris flowers into different species based on their physical measurements.



The model predicts the flower species using:



Sepal length



Sepal width



Petal length



Petal width



This project demonstrates a complete supervised learning pipeline, suitable for beginners in Data Science and Machine Learning.



📂 **Dataset**



File name: iris.csv



Dataset: Iris Flower Dataset



Target Column: Species



Features Used:



SepalLengthCm



SepalWidthCm



PetalLengthCm



PetalWidthCm



Target Classes:



Iris-setosa



Iris-versicolor



Iris-virginica



⚙️ **Technologies \& Libraries Used**



Python



Pandas



Scikit-learn



🔄 Project Workflow

1️⃣ **Import Required Libraries**



Libraries for data handling, model building, and evaluation are imported.



2️⃣ **Load Dataset**



The dataset is loaded using pandas.read\_csv().



3️⃣ **Feature \& Target Separation**



X: Feature variables (flower measurements)



y: Target variable (Species)



4️⃣ Label Encoding



Since the target variable contains text labels, Label Encoding is applied to convert them into numeric form.



5️⃣ Train-Test Split



80% data used for training



20% data used for testing



6️⃣ Model Creation



Algorithm used: K-Nearest Neighbors (KNN)



Number of neighbors (k) = 5



7️⃣ Model Training



The KNN model is trained using training data.



8️⃣ Prediction



Predictions are made on the test dataset.



9️⃣ Model Evaluation



The model performance is evaluated using:



Accuracy Score



Confusion Matrix



Classification Report (Precision, Recall, F1-score)



📊 **Output Example**



Displays overall classification accuracy



Shows confusion matrix for class-wise prediction analysis



Provides detailed classification report for each Iris species

