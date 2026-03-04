import pandas as pd
import random
from faker import Faker

fake = Faker()

products = ["Laptop", "Phone", "Tablet", "Headphones"]
regions = ["North", "South", "East", "West"]

data = []

for i in range(10000):
    data.append({
        "order_id": i + 1,
        "customer_id": random.randint(100, 999),
        "product": random.choice(products),
        "region": random.choice(regions),
        "quantity": random.randint(1, 5),
        "unit_price": random.randint(200, 2000),
        "order_date": fake.date_this_year()
    })

df = pd.DataFrame(data)
df.to_csv("data/raw_sales.csv", index=False)

print("10,000 records generated.")