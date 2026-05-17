from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")
if mongo_uri == None:
    raise EnvironmentError("mong_uri is None")

try: 
    client = MongoClient(mongo_uri)
except:
    print("Error to connect to client")
    
database = client ["posts-app"]
users = database["users"]
posts = database["posts"]
comments = database["comments"]
likes = database["likes"] 
    