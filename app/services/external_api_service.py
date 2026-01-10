from pymongo import MongoClient
import os 
from dotenv import load_dotenv

load_dotenv()
URI = os.getenv("URI")

class DBConnection:

    @staticmethod
    def connect_to_db(): 
        try:
            client = MongoClient(URI)
            print("Connected successfully")
            return client
        except Exception as e:
            raise Exception("Error: can't connect to db", e)
    

class DBCrud:

    conn = DBConnection.connect_to_db()
    mydb = conn["special_data_force"]
    mycol = mydb["data_force"] 

