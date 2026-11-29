# 1. Replace the first 5 passenger names

import pandas as pd

titanic_csv = pd.read_csv(r"C:\Users\Ravis\Documents\Riddhima\python\data science\titanic.csv")

titanic_csv.loc[0:4, "Name"] = "Test Passenger"


# 2. Change the Fare of rows 10–15 to 999

titanic_csv.loc[10:15, "Fare"] = 999


# 3. Verify the changes

print("First 5 modified names:")
print(titanic_csv.loc[0:4, "Name"])


print("\nModified Fare of rows 10–15:")
print(titanic_csv.loc[10:15, ["Name", "Fare"]])