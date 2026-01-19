# pip install pymongo pandas gridfs
# apt-get install python-pymongo

import pandas as pd
from pymongo import MongoClient
import gridfs
import json

# Read the tab-separated file into a DataFrame
df = pd.read_csv('large_text_file.txt', sep='\t')

# Define the structure for the document
document = {
    "file_name": "sample01.txt",
    "tag": "tag01",
    "year": 2024,
    "details": df.to_dict(orient='records')  # Convert DataFrame to list of dictionaries
}

# Option 1: Use GridFS for large data
# ------------------------------------------

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['your_database']
fs = gridfs.GridFS(db)

# Convert the document to JSON and upload it using GridFS
json_data = json.dumps(document)
fs.put(json_data.encode('utf-8'), filename='large_subscriber_data.json')

# Option 2: Chunk the details
# ------------------------------------------
# Define the chunk size (adjust based on size of each record)
chunk_size = 10000

# Split the DataFrame into chunks and insert them as separate documents
for start in range(0, len(df), chunk_size):
    end = start + chunk_size
    chunk = df.iloc[start:end].to_dict(orient='records')
    
    # Create the document structure for each chunk
    chunk_document = {
        "file_name": "sample01.txt",
        "tag": "tag01",
        "year": 2024,
        "details": chunk
    }
    
    # Insert the chunk into MongoDB
    collection = db['your_collection']
    collection.insert_one(chunk_document)
# ------------------------------------------

# Retrieve the data from MongoDB: Retrieve from GridFS
file_data = fs.find_one({'filename': 'large_subscriber_data.json'})
json_data = file_data.read().decode('utf-8')
document_from_mongo = json.loads(json_data)

# Retrieve the data from MongoDB: Retrieve from MongoDB Collection
cursor = collection.find({"file_name": "sample01.txt"})
for doc in cursor:
    print(doc)

