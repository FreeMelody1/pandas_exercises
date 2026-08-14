"""Generate a small, self-contained retail sales dataset for the visualization template."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

n = 480
regions = np.array(["East", "West", "North", "South"])
categories = np.array(["Electronics", "Clothing", "Home", "Food"])
channels = np.array(["Online", "Store"])
customer_types = np.array(["New", "Returning"])
products = {
    "Electronics": ["Laptop", "Headphones", "Phone", "Tablet"],
    "Clothing": ["Jacket", "Sneakers", "T-Shirt", "Jeans"],
    "Home": ["Lamp", "Chair", "Desk", "Rug"],
    "Food": ["Coffee", "Snacks", "Tea", "Chocolate"],
}
base_price = {
    "Laptop": 899,
    "Headphones": 79,
    "Phone": 699,
    "Tablet": 429,
    "Jacket": 89,
    "Sneakers": 119,
    "T-Shirt": 25,
    "Jeans": 59,
    "Lamp": 45,
    "Chair": 149,
    "Desk": 229,
    "Rug": 99,
    "Coffee": 12,
    "Snacks": 8,
    "Tea": 10,
    "Chocolate": 6,
}

dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(
    rng.integers(0, 365, size=n), unit="D"
)
region = rng.choice(regions, size=n, p=[0.32, 0.28, 0.22, 0.18])
category = rng.choice(categories, size=n, p=[0.30, 0.25, 0.20, 0.25])
channel = rng.choice(channels, size=n, p=[0.62, 0.38])
customer_type = rng.choice(customer_types, size=n, p=[0.35, 0.65])
product = [
    rng.choice(products[cat]) for cat in category
]
unit_price = np.array(
    [base_price[p] * rng.uniform(0.9, 1.1) for p in product]
).round(2)
quantity = rng.integers(1, 8, size=n)
# Online orders tend to be slightly larger; returning customers spend more.
quantity = np.where(channel == "Online", quantity + rng.integers(0, 2, size=n), quantity)
quantity = np.clip(quantity, 1, 10)
revenue = (unit_price * quantity).round(2)
satisfaction = rng.integers(3, 6, size=n)
satisfaction = np.where(customer_type == "New", satisfaction - rng.integers(0, 2, size=n), satisfaction)
satisfaction = np.clip(satisfaction, 1, 5)

df = pd.DataFrame(
    {
        "date": dates,
        "order_id": np.arange(10001, 10001 + n),
        "region": region,
        "category": category,
        "product": product,
        "channel": channel,
        "customer_type": customer_type,
        "quantity": quantity,
        "unit_price": unit_price,
        "revenue": revenue,
        "satisfaction": satisfaction,
    }
).sort_values("date").reset_index(drop=True)

out = Path(__file__).with_name("sample_sales.csv")
df.to_csv(out, index=False)
print(f"Wrote {len(df)} rows to {out}")
print(df.head())
print(df.dtypes)
