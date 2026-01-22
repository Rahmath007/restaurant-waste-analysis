import random
import csv
from datetime import datetime, timedelta

from menu_config import MENU_ITEMS, PLATE_PRICES, DISH_TO_PLATE


TIME_SLOTS = ["Morning", "Afternoon", "Evening"]
WASTE_REASONS = ["Expired", "Overproduction", "Damaged"]


def random_date(last_days=90):
    today = datetime.today()
    return today - timedelta(days=random.randint(0, last_days))


def generate_waste_row():
    item = random.choice(MENU_ITEMS)
    plate_colour = DISH_TO_PLATE[item]
    plate_price = PLATE_PRICES[plate_colour]
    
    time_slot = random.choices(
        TIME_SLOTS,
        weights=[1,2,4],
        k=1
    )[0]
    
    if time_slot == "Evening":
        quantity = random.randint(2, 5)
    elif time_slot == "Afternoon":
        quantity = random.randint(1, 4)
    else:
        quantity = random.randint(1, 2)
    
    
    waste_value = round(plate_price * quantity, 2)
    
    reason = random.choice(WASTE_REASONS)
    
    return {
        "date": random_date().strftime("%Y-%m-%d"),
        "time_slot": time_slot,
        "item_name": item,
        "plate_colour": plate_colour,
        "plate_price": plate_price,
        "quantity_wasted": quantity,
        "waste_value": waste_value,
        "reason": reason
    }
    
def generate_dataset(rows=1000):
    return [generate_waste_row() for _ in range(rows)]
    

def save_to_csv(data, filepath="data/waste_logs.csv"):
    with open(filepath, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
        
if __name__ == "__main__":
    dataset = generate_dataset(1200)
    save_to_csv(dataset)
    print(f"Generated {len(dataset)} waste records")
