import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Dataset
data = {
    "Soil":[0,1,2,0],
    "Season":[0,1,2,1],
    "Crop":[0,1,2,3]
}

df = pd.DataFrame(data)

X = df[["Soil","Season"]]
y = df["Crop"]

model = DecisionTreeClassifier()
model.fit(X,y)

# Crop mapping
crop_names = {
    0:"Watermelon 🍉",
    1:"Wheat 🌾",
    2:"Rice 🍚",
    3:"Potato 🥔"
}

# User Input
soil = int(input("Enter Soil (0=Sandy, 1=Clay, 2=Loamy): "))
season = int(input("Enter Season (0=Summer, 1=Winter, 2=Rainy): "))

input_data = pd.DataFrame([[soil, season]], columns=["Soil","Season"])
prediction = model.predict(input_data)

crop = crop_names[prediction[0]]

print("\nRecommended Crop:", crop)
print("This crop is suitable for your soil and season conditions.")