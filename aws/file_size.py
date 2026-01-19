# pip install boto3
import boto3

# Initialize a session using Boto3
s3_client = boto3.client('s3')

# Define the bucket and object key (file path)
bucket_name = 'your-bucket-name'
file_key = 'path/to/your/file.txt'

# Use head_object to retrieve metadata, including file size
response = s3_client.head_object(Bucket=bucket_name, Key=file_key)

# Get the file size in bytes
file_size = response['ContentLength']

print(f"File size: {file_size} bytes")
