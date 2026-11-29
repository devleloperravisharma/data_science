# 1. Get Name and Fare of passengers whose Age is between 20 and 40
import pandas as pd

titanic_csv = pd.read_csv(r"C:\Users\Ravis\Documents\Riddhima\python\data science\titanic.csv")


result1 = titanic_csv.loc[
    (titanic_csv["Age"] >= 20) & (titanic_csv["Age"] <= 40),
    ["Name", "Fare", "Age"]
]

print(result1)


# 2. Get Fare, Name, and Pclass of passengers who paid Fare > 100

result2 = titanic_csv.loc[
    titanic_csv["Fare"] > 100,
    ["Fare", "Name", "Pclass"]
]

print(result2)

print("\nnext result")
# 3. Extract Name of passengers who survived and are in 3rd class

result3 = titanic_csv.loc[
    (titanic_csv["Survived"] == 1) & (titanic_csv["Pclass"] == 3),
    ["Name", "Pclass"]]

print(result3)