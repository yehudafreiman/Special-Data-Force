from pymongo import MongoClient
URI = "mongodb+srv://meirg:HxDGLWDvLaLvgJBV@cluster0.a8kyzcd.mongodb.net/"

def connect_to_db(): 
    try:
        client = MongoClient(URI)
        print("Connected successfully")
        return client
    except Exception as e:
        raise Exception("Error: can't connect to db", e)
    

conn = connect_to_db()
mydb = conn["special_data_force"]
mycol = mydb[""]

mydict = { "name": "John", "address": "Highway 37" }

x = mycol.insert_one(mydict)

