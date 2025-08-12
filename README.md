# AWS Serverless Image Classification API

This project is a **serverless AI API** that classifies images using a pre-trained MobileNetV2 model on AWS Lambda.

## Features
- Serverless Deployment with AWS Lambda
- Public API via API Gateway
- Image classification using MobileNetV2 (ImageNet)

## Tech Stack
- AWS Lambda
- AWS API Gateway
- Python + TensorFlow
- Pillow

## AWS Deployment Steps
1. Create Lambda Function (Python 3.9)
2. Zip code + dependencies
3. Upload to Lambda
4. Add API Gateway POST trigger
5. Test with Postman

## Example API Request
```json
{
  "image": "BASE64_IMAGE_STRING"
}
```

## Example API Response
```json
{
  "predictions": [
    {"label": "n02123045", "description": "tabby cat", "probability": 0.87},
    {"label": "n02123159", "description": "tiger cat", "probability": 0.09},
    {"label": "n02124075", "description": "Egyptian cat", "probability": 0.02}
  ]
}
```
