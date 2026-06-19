import json
import logging
import boto3
from botocore.exceptions import ClientError
from decimal import Decimal

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize AWS clients
s3_client = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')

# Configuration
DYNAMODB_TABLE_NAME = 'GlobalUsersTable' # Ensure this table is configured as a Global Table

def lambda_handler(event, context):
    """
    AWS Lambda handler triggered by S3 ObjectCreated events.
    Downloads the JSON file from S3, parses it, and performs a batch write to DynamoDB.
    """
    logger.info(f"Received event: {json.dumps(event)}")
    
    table = dynamodb.Table(DYNAMODB_TABLE_NAME)
    
    for record in event.get('Records', []):
        bucket_name = record['s3']['bucket']['name']
        object_key = record['s3']['object']['key']
        
        logger.info(f"Processing file {object_key} from bucket {bucket_name}")
        
        try:
            # 1. Extract: Get the file from S3
            response = s3_client.get_object(Bucket=bucket_name, Key=object_key)
            file_content = response['Body'].read().decode('utf-8')
            
            # 2. Transform: Parse JSON data
            # Use parse_float=Decimal since DynamoDB requires floats to be Decimals in boto3
            json_data = json.loads(file_content, parse_float=Decimal)
            
            if not isinstance(json_data, list):
                logger.error("JSON file must contain a list of objects.")
                continue
                
            # 3. Load: Batch write into DynamoDB
            logger.info(f"Parsed {len(json_data)} records. Starting DynamoDB Batch Write...")
            with table.batch_writer() as batch:
                for item in json_data:
                    # Example of item validation or transformation could go here
                    batch.put_item(Item=item)
                    
            logger.info(f"Successfully migrated {len(json_data)} records from {object_key} to DynamoDB Table {DYNAMODB_TABLE_NAME}.")
            
        except ClientError as e:
            logger.error(f"AWS ClientError processing {object_key}: {e}")
            raise e
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing JSON from {object_key}: {e}")
            raise e
        except Exception as e:
            logger.error(f"Unexpected error processing {object_key}: {e}")
            raise e

    return {
        'statusCode': 200,
        'body': json.dumps('ETL Process completed successfully!')
    }
