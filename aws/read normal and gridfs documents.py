from pymongo import MongoClient
import gridfs

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['your_database']

collection = db['your_collection']

# Try to find the document in the regular collection
document = collection.find_one({'file_name': 'sample01.txt'})  # Use appropriate query

if document:
    print("Document found in collection:", document)

if not document:
    # Initialize GridFS
    fs = gridfs.GridFS(db)

    # Try to retrieve the file from GridFS
    # Use the appropriate query
    file_data = fs.find_one({'filename': 'sample01.txt'})  

    if file_data:
        # Read the file contents
        file_content = file_data.read().decode('utf-8')
        print("File found in GridFS:", file_content)
    else:
        print("Document not found in collection or GridFS.")
