import pandas as pd
import random
import os

# Create folders
os.makedirs("data/raw", exist_ok=True)

products = ["laptop", "mouse", "keyboard", "monitor", "tablet", "headphones"]

bad_amounts = ["TWENTY", "ONE HUNDRED", "??", "N/A"]
customers = [f"C{str(i).zfill(3)}" for i in range(1, 201)]

rows = []

for i in range(1, 201):

    amount = random.choice([
        random.randint(20, 2000),   # good value
        None,                       # missing
        random.choice(bad_amounts), # corrupted
        -random.randint(10, 200)    # negative (outlier)
    ])

    rows.append({
        "order_id": 100 + i,
        "customer_id": random.choice(customers),
        "product": random.choice(products),
        "amount": amount,
        "date": f"2024-01-{random.randint(10,28)}"
    })

df = pd.DataFrame(rows)

df.to_csv("data/raw/sales_messy.csv", index=False)

print("✅ Messy dataset created at data/raw/sales_messy.csv")
