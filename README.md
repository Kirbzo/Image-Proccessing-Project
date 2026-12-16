# Image Proccessing Project

This project implements a serverless image processing pipeline using AWS. It accepts an image request through a API Gateway, triggers a AWS Step Function workflow, and uses an AWS Lambda function with Pillow to resize the image before storing the result in a S3 Bucket. 

## Pipeline

The pipeline is as follows

1. the API Gateway recives an HTTP POST request with the S3 bucket and image keye
2. AWS Step Functions starts and managers the workflow
3. AWS Lambda grabs the original image from the S3 Bucket and resizes it in Pillow
4. Stores the newly sized image inside a seperate S3 output Bucket
5. State machine checks the lambdas response and sends a Success or Fail


## Services Used

- Amazon S3
- AWS Lambda
- AWS Step functions
- Amazon API Gateway
- AWS IAM
- Python 3.14
- Pillow


# How to run

To reproduce my results, you need to configure the required S3 buckets, lambda functions, and Pillow dependency later, the proper IAM permissions, Step Functions workflow, and API Gateway integration

## Configuration

You will also be required to name a bucket with the enviornment variable: RESIZED_BUCKET_NAME
Its the name of the destination S3 Bucket and where the resized image will be placed

Lambda execution role will be required to read objects from the original S3 Bucket and write objects to the resized S3 bucket
Step function execution role will require permission to invoke the lambda function
API Gateway will need an execution role that has permission to start the Step Function state machine

## API Request

You will need to send a HTTP POST request to the deployed API Gateway endpoint with the following JSON (Your own naming convension):
{
  "bucket": "YOUR_BUCKET_NAME"
  "key": "YOUR_IMAGE_FILE_NAME"
}

## Image Process Configuration 

What should happen during the image processing is the following

- Retrieves the original image from the S3
- Resizes it to fit within the 128 x 128 image with keeping the aspect ratio
- Uploads the result to the destination S3 bucket

## Testing

This was tested by sending an HTTP POST request through API Gateway. The resulting Step Functions execution did successfully invoke the Lambda, processed the image successfully, and stored it in the resized output in the destination S3 bucket.
