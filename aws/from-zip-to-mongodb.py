import boto3
import zipfile
import io
import pandas as pd
from pymongo import MongoClient


# Initialize S3 and MongoDB clients
s3_client = boto3.client('s3')
mongo_client = MongoClient('mongodb://localhost:27017/')  # Change to your MongoDB URI   # noqa

# Configuration variables
source_bucket = 'your-source-bucket'
destination_bucket = 'your-destination-bucket'
zip_file_key = 'your-zip-file.zip'
search_string = 'filter-string'  # Define the string to filter filenames in the zip   # noqa

# MongoDB collection setup
db = mongo_client['your_database']
collection = db['your_collection']


# Function to download the zip file from S3
def download_zip_from_s3(bucket, key):
    zip_obj = s3_client.get_object(Bucket=bucket, Key=key)
    buffer = io.BytesIO(zip_obj['Body'].read())
    return buffer


# Function to extract and process specific files
def process_zip_file(buffer, search_string, destination_bucket):
    with zipfile.ZipFile(buffer) as z:
        for file_info in z.infolist():
            # Check if the file matches the search string
            if search_string in file_info.filename:
                # Extract the file
                with z.open(file_info.filename) as f:
                    # Assuming the file is a CSV, load it into a pandas DataFrame  # noqa
                    df = pd.read_csv(f)

                    # Process the DataFrame as needed
                    print(f'Processing file: {file_info.filename}')
                    print(df.head())  # Show the first few rows for verification   # noqa

                    # Move the file to the destination S3 bucket
                    upload_to_s3(destination_bucket, file_info.filename, f)

                    # Upload the DataFrame to MongoDB
                    upload_to_mongodb(df)


# Function to upload a file to S3
def upload_to_s3(bucket, filename, file_data):
    s3_client.put_object(Bucket=bucket, Key=filename, Body=file_data)
    print(f'File {filename} uploaded to {bucket}')


# Function to upload a DataFrame to MongoDB
def upload_to_mongodb(df):
    # Convert DataFrame to a list of dictionaries and insert into MongoDB
    data = df.to_dict(orient='records')
    collection.insert_many(data)
    print('Data uploaded to MongoDB')


# Main script
buffer = download_zip_from_s3(source_bucket, zip_file_key)
process_zip_file(buffer, search_string, destination_bucket)
