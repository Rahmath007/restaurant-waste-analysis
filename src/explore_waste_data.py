import pandas as pd

df = pd.read_csv("data/waste_logs.csv")


waste_by_time = df.groupby("time_slot")["waste_value"].sum()
print(waste_by_time)


waste_by_colour = df.groupby("plate_colour")["waste_value"].sum()
print(waste_by_colour.sort_values(ascending=False))


print(df[["quantity_wasted", "waste_value"]].corr())


print(df[df["waste_value"] <= 0])


print(df.isna().sum())


print(len(df))

print(df.head(5))

print(df.dtypes)