import os
from dotenv import load_dotenv
from pymongo import MongoClient
from openai import OpenAI

load_dotenv()

mongo_uri = os.getenv("MONGODB_URI")

# Mongo DB Connection
client = MongoClient(mongo_uri)  
print("✅ Connected to MongoDB")
db = client['career_bot']
chat_collection = db['chat']

#OpenAi client
client_ai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
