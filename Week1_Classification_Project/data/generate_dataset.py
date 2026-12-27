"""Generate the fictional Day 1 dataset. No real customer or business data."""
from pathlib import Path
import random
import csv

random.seed(42)
ROOT = Path(__file__).resolve().parent
cities = ["Multan", "Lahore", "Karachi", "Islamabad", "Faisalabad"]
products = {"USB Cable": 550, "Mouse": 1400, "Keyboard": 2500,
            "Headphones": 3200, "Power Bank": 4500}
rows = []
for i in range(197):
    month = random.choices([9, 10, 11], weights=[25, 35, 40])[0]
    product = random.choices(list(products), weights=[30, 25, 20, 15, 10])[0]
    city = random.choices(cities, weights=[40, 25, 17, 12, 6])[0]
    rows.append({
        "order_id": f"ORD-{i+1:03d}",
        "order_date": f"2026-{month:02d}-{random.randint(1, 28):02d}",
        "product": product,
        "quantity": random.choices([1, 2, 3, 4, 5], weights=[45, 30, 15, 7, 3])[0],
        "unit_price_pkr": products[product] + random.choice([-100, -50, 0, 50, 100]),
        "city": city,
    })

# Deliberately planted data-quality issues for exploration and subsequent cleaning.
for i, column in [(3, "city"), (12, "city"), (22, "product"),
                  (30, "quantity"), (44, "unit_price_pkr"), (55, "order_date")]:
    rows[i][column] = ""
rows[65]["city"] = "multan"
rows[66]["city"] = "Multan "
rows[67]["city"] = "Lahor"
rows[68]["product"] = "usb cable"
rows[69]["quantity"] = -2
rows[70]["quantity"] = 0
rows[71]["quantity"] = 80
rows[72]["unit_price_pkr"] = 0
rows[73]["unit_price_pkr"] = 95000
rows[74]["order_date"] = "2026-11-31"

# Exactly 200 records, including three deliberately repeated complete rows.
rows.extend(rows[i].copy() for i in [5, 15, 25])
with (ROOT / "shop_orders.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print(f"Created {len(rows)} rows.")
