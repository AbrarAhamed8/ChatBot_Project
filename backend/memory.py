from pymongo import MongoClient

client = MongoClient("mongodb+srv://chat_bot:Ahamed0@cluster0.4gtl7ay.mongodb.net/")
db = client['chatbot']
collection = db['users']

def get_user_profile(user_id):
    doc = collection.find_one({"user_id": user_id})
    return doc or {"user_id": user_id, "history": [], "profile": {}}

def update_user_profile(user_id, data):
    collection.update_one({"user_id": user_id}, {"$set": data}, upsert=True)