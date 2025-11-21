from pymongo import MongoClient

MONGO_URI = "mongodb+srv://anshumanjofficial_db_user:@cluster0.juigpoj.mongodb.net/notes?retryWrites=true&w=majority&tls=true"

conn = MongoClient(MONGO_URI)
