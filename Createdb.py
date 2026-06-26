from pymongo import MongoClient
import random
from datetime import datetime, timedelta

client =MongoClient('mongodb://sa:abrakadabra@localhost:27017/?authSource=admin')
db = client["FireDetection"]
collection = db["Sale"]



product_types = ["کویل", "ورق", "لوله", "پروفیل"]
steel_grades = ["ST37", "ST52", "SS400", "A36"]
destinations = ["تهران", "اصفهان", "شیراز", "تبریز", "مشهد"]
deliveries = ["تحویل داده شد", "در انتظار", "در حال ارسال"]

documents = []

for i in range(500):
    date = datetime(2022, 1, 1) + timedelta(days=random.randint(0, 730))
    
    doc = {
        "ORDERNO": f"ORD-{1000 + i}",
        "ProductType": random.choice(product_types),
        "THICKNESS": round(random.uniform(0.3, 3.0), 2),
        "WEIGHT": round(random.uniform(100, 5000), 2),
        "WIDTH": round(random.uniform(500, 2000), 2),
        "SteelGrade": random.choice(steel_grades),
        "Delivery": random.choice(deliveries),
        "FinishDate": date,
        "Dest": random.choice(destinations)
    }
    documents.append(doc)

collection.insert_many(documents)
print("✅ ۵۰۰ رکورد وارد شد")