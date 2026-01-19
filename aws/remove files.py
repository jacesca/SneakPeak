# Delete files
from pymongo import MongoClient
import gridfs

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['your_database']

# Create GridFS instance with the appropriate collection prefix (if any)
fs = gridfs.GridFS(db, collection='large_files')

# Find the file by filename (or other criteria)
file_data = fs.find_one({'filename': 'large_subscriber_data.json'})

if file_data:
    # Get the file's unique ID (_id)
    file_id = file_data._id

    # Delete the file from GridFS
    fs.delete(file_id)
    print(f"File with ID {file_id} has been deleted from GridFS")
else:
    print("File not found in GridFS")


# Verify
file_data = fs.find_one({'filename': 'large_subscriber_data.json'})
if file_data:
    print("File still exists")
else:
    print("File successfully deleted")
