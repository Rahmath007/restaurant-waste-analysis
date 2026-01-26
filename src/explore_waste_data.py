import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/waste_logs.csv")

time_slots = df["time_slot"].sort_values(ascending=True).unique()

waste_by_time = (df.groupby("time_slot")["waste_value"]
                .sum()
                .sort_values(ascending=True)
)
print(waste_by_time)



waste_by_colour = (df.groupby("plate_colour")["waste_value"]
                    .sum()
                    .sort_values(ascending=False)
)
print(waste_by_colour)


waste_by_item = (df.groupby("item_name")["waste_value"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
)

waste_by_colour_and_time = (df.groupby(["plate_colour", "time_slot"])["waste_value"]
                            .sum()
                            .sort_values(ascending=False)
)

print(waste_by_colour_and_time.head(5))






waste_by_time.plot(kind="bar")
plt.title("Total Waste Value by Time Slot")
plt.xlabel("Time Slot")
plt.ylabel("Total Waste Value (£)")
plt.tight_layout()
plt.savefig("outputs/waste_by_time_slot.png")
plt.show()


waste_by_colour.plot(kind="bar")
plt.title("Total Waste Value by Plate Colour")
plt.xlabel("Plate Colour")
plt.ylabel("Total Waste Value (£)")
plt.tight_layout()
plt.savefig("outputs/waste_by_plate_colour.png")
plt.show()


waste_by_item.plot(kind="bar")
plt.title("Top 10 Wasted Menu Items by Waste Value")
plt.xlabel("Menu Item")
plt.ylabel("Total Waste Value (£)")
plt.tight_layout()
plt.show()


waste_by_colour_and_time.plot(kind="bar", stacked=True)
plt.title("Waste Value by Plate Colour and Time Slot")
plt.xlabel("Plate Colour")
plt.ylabel("Total Waste Value (£)")
plt.tight_layout()
plt.show()