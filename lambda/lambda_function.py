import json
import boto3
import os
from PIL import Image
from io import BytesIO

S3 = boto3.client('s3')

def lambda_handler(event, context):
    # TODO implement
    try:
        bucket = event['bucket']
        key = event['key']
        
        
        # get image from s3
        response = S3.get_object(Bucket=bucket, Key=key)
        image_content = response['Body'].read()
        
        # resize image
        image = Image.open(BytesIO(image_content))
        image = image.resize((128, 128))
        image = image.convert('RGB')
        
        # save image to bytes
        buffer = BytesIO()
        image.save(buffer, 'JPEG')
        buffer.seek(0)
        
        # upload image to s3
        rezised_bucket = os.environ['RESIZED_BUCKET_NAME']
        output_key = f"resized_{key}"

        S3.put_object(
            Bucket=rezised_bucket,
            Key=output_key,
            Body=buffer,
            ContentType='image/jpeg'
        )
    
        return {
            'success': True,
            'message': 'Image resized successfully',
            'output_bucket': rezised_bucket,
            'output_key': output_key
        }

    except Exception as e:
        print(e)
        return {
            'success': False,
            'message': str(e)
        }

