import os
from dotenv import load_dotenv
from pymongo import MongoClient
from openai import OpenAI

load_dotenv()

# Mongo DB Connection
client = MongoClient("mongodb://127.0.0.1:27017")  
print("✅ Connected to MongoDB")
db = client['career_bot']
chat_collection = db['chat']

#OpenAi client
client_ai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
