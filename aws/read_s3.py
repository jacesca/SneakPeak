# pip install boto3
# Source: https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/python/example_code/s3/s3_basics/bucket_wrapper.py#L85
import boto3

# Create an S3 client
s3_client = boto3.client(
    "s3",
    aws_access_key_id="YOUR_ACCESS_KEY",
    aws_secret_access_key="YOUR_SECRET_KEY"
)

# Read an object from the bucket
response = s3_client.get_object(Bucket="your-bucket-name", Key="your-object-key")

# Read the object's content as text
object_content = response["Body"].read().decode("utf-8")

# Process or use the content as needed
print(object_content)

# List buckets
buckets = list(s3_client.buckets.all())
