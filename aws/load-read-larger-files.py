# ------------------------------------------------------------------
# Modified Upload Code with Custom GridFS Collection Name
# ------------------------------------------------------------------
from pymongo import MongoClient
import gridfs
import pandas as pd
import json

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['your_database']

# Create a GridFS instance with a custom collection prefix (e.g., "large_files")
fs = gridfs.GridFS(db, collection='large_files')

# Load the large text file into a pandas DataFrame
df = pd.read_csv('large_text_file.txt', sep='\t')

# Define the document structure
document = {
    "file_name": "sample01.txt",
    "tag": "tag01",
    "year": 2024,
    "details": df.to_dict(orient='records')
}

# Convert the document to JSON and upload it using GridFS with the custom collection
json_data = json.dumps(document)
fs.put(json_data.encode('utf-8'), filename='large_subscriber_data.json')

print("File uploaded to GridFS under custom collection 'large_files'")


# ------------------------------------------------------------------
# Retrieving the File from the Custom Collection:
# ------------------------------------------------------------------
# Connect to MongoDB and access the custom GridFS collection
fs = gridfs.GridFS(db, collection='large_files')

# Retrieve the file from the custom GridFS collection
file_data = fs.find_one({'filename': 'large_subscriber_data.json'})

if file_data:
    file_content = file_data.read().decode('utf-8')
    document_from_mongo = json.loads(file_content)
    print("File content:", document_from_mongo)
else:
    print("File not found in GridFS")
