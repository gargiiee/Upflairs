import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Step 1: Dataset
data = {
    "Income": [30000, 20000, 50000, 25000, 40000, 15000, 60000, 35000],
    "CreditScore": [650, 600, 700, 620, 680, 580, 720, 660],
    "LoanAmount": [100000, 150000, 200000, 120000, 180000, 130000, 220000, 140000],
    "Approved": [1, 0, 1, 0, 1, 0, 1, 1]
}

df = pd.DataFrame(data)

# Step 2: Features & Target
X = df[["Income", "CreditScore", "LoanAmount"]]
y = df["Approved"]

# Step 3: Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 4: Train Model
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 5: User Input
income = float(input("Enter your Income: "))
credit = int(input("Enter Credit Score: "))
loan = float(input("Enter Loan Amount: "))

# Fix warning (use DataFrame)
input_data = pd.DataFrame([[income, credit, loan]], columns=["Income", "CreditScore", "LoanAmount"])

prediction = model.predict(input_data)

# Step 6: Output
if prediction[0] == 1:
    print("✅ Loan Approved")
else:
    print("❌ Loan Rejected")