from pymongo import MongoClient
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

mongo_uri = os.getenv("MONGODB_URI")

# Mongo DB Connection (Atlas ready)
client = MongoClient(mongo_uri)
print("✅ Connected to MongoDB Atlas")
db = client['career_bot']
chat_collection = db['chat']

# OpenAI client
client_ai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
