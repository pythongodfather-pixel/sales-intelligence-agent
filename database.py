import json
from pymongo import MongoClient

def get_connection():
    client = MongoClient("mongodb://sa:abrakadabra@localhost:27017/?authSource=admin")
    db = client["FireDetection"] 
   
    return db


def query_database(filter_query: dict = None):
    """اجرای کوئری دلخواه روی collection Sale"""
    try:
        if filter_query is None:
            filter_query = {}
        
        db = get_connection()
        collection = db["Sale"]
        
        results = list(collection.find(filter_query))
        
        for r in results:
            r["_id"] = str(r["_id"])
        
        return json.dumps(results, ensure_ascii=False, default=str)
    
    except Exception as e:
        return f"خطا: {str(e)}"


def get_sales_summary():
    db = get_connection()
    collection = db["Sale"]
    
    pipeline = [
        {
            "$group": {
                "_id": {
                    "year": {"$year": "$FinishDate"},
                    "productType": "$ProductType"
                },
                "count": {"$sum": 1},
                "total_weight": {"$sum": "$WEIGHT"}
            }
        },
        {"$sort": {"_id.year": -1}}
    ]
    
    results = list(collection.aggregate(pipeline))
    return json.dumps(results, ensure_ascii=False, default=str)



    


def get_order_status(order_no: str):
    db = get_connection()
    collection = db["Sale"]
    
    result = collection.find_one({"ORDERNO": order_no})
    
    if result:
        result["_id"] = str(result["_id"])
        return json.dumps(result, ensure_ascii=False, default=str)
    else:
        return "سفارش پیدا نشد"


def get_sales_by_product(product_type: str):
    db = get_connection()
    collection = db["Sale"]
    
    pipeline = [
        {"$match": {"ProductType": product_type}},
        {
            "$group": {
                "_id": None,
                "count": {"$sum": 1},
                "total_weight": {"$sum": "$WEIGHT"},
                "avg_thickness": {"$avg": "$THICKNESS"}
            }
        }
    ]
    
    results = list(collection.aggregate(pipeline))
    return json.dumps(results, ensure_ascii=False, default=str)


def get_sales_by_date_range(start_date: str, end_date: str):
    from datetime import datetime
    
    db = get_connection()
    collection = db["Sale"]
    
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    
    pipeline = [
        {"$match": {"FinishDate": {"$gte": start, "$lte": end}}},
        {
            "$group": {
                "_id": "$ProductType",
                "count": {"$sum": 1},
                "total_weight": {"$sum": "$WEIGHT"}
            }
        }
    ]
    
    results = list(collection.aggregate(pipeline))
    return json.dumps(results, ensure_ascii=False, default=str)