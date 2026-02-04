import pandas as pd


# Load the CSV file into a DataFrame
df = pd.read_csv("Testing.csv")

list =[[1,12], [2,13], [3,14]]

df2 = pd.DataFrame(list, columns=["ID", "Value"])

# Display the first row of the DataFrame
# print(df.head)

print("Number of rows:", len(df))
print("Columns in DataFrame:", len(df.columns))

df = df.dropna(subset=["OrderID"])
print("\nDataFrame after dropping rows with missing OrderID:")
print(df.head)


df = df.drop(df.query("OrderID == 7077").index)
print(df.head)


print("OrderID greater than 1000:")
print(df.query("OrderID > 1000")[["OrderID", "City"]])

# print(df.filter(["OrderID", "City"]))
print("RIGHT HERE")
print(df.query("Channel == 'Online'")[["OrderID"]])

# df["PromotionName"] = df["PromotionName"].str.upper()

# print(df.filter(["OrderID", "PromotionName"]))

# df["PromotionName"] = df["PromotionName"].str.lower()

# print(df.filter(["OrderID", "PromotionName"]))

df.pop("OrderID")
df["Profitx2"] = df["Profit"] * 2

print("\nDataFrame after popping OrderID column:")
print(df.head(5))
# print(df.columns)

print(df["City"])