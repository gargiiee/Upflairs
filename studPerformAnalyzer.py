import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Step 1: Create Dataset
data = {
    "StudyHours": [2, 5, 8, 1, 6, 3, 7, 4],
    "Attendance": [60, 75, 90, 50, 80, 65, 85, 70],
    "Result": [0, 1, 1, 0, 1, 0, 1, 1]
}

df = pd.DataFrame(data)

# Step 2: Separate Features & Target
X = df[["StudyHours", "Attendance"]]
y = df["Result"]

# Step 3: Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 4: Train Model
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 5: Predict
study = float(input("Enter study hours: "))
attendance = float(input("Enter attendance: "))

prediction = model.predict([[study, attendance]])

if prediction[0] == 1:
    print("Prediction: Student will PASS ✅")
else:
    print("Prediction: Student will FAIL ❌")