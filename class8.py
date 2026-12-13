import pandas as pd

iris = pd.read_csv(r"C:\Users\Ravis\Documents\Riddhima\python\data science\iris.csv")

print(iris)

print("\n")

print(iris.info()) # doesn't exactly require the print statement

print("\n")

print(iris.head())

print("\n")

print(iris.tail())

print("\n")

print(iris.head(10))

print("\n")

number_of_values = iris["sepal_width"].count()

# or you could do

number_of_values2 = iris.agg({"sepal_width" : "count"})

print(number_of_values) # counts just how many there are without specifics

print("\n")

print(iris["species"].value_counts())

print("\n")

print(iris["sepal_width"].value_counts()) # value count counts for the specific values

print("\n")

greater_than_5 = iris[(iris["sepal_length"]  > 5) & (iris["species"] == "setosa")]

print(greater_than_5)

print("\n")

# sepal_length, petal_length, and species for whose petal_length is greater than 5

petal_length_5 = iris[(iris["petal_length"] > 5)]

all_wanted_values = petal_length_5[["petal_length", "sepal_length", "species"]]

print(all_wanted_values)

print("\n")

setosa_virginica = iris[(iris["species"] == "setosa") | (iris["species"] == "virginica")]

print(setosa_virginica)