import json
import base64
import io
from PIL import Image
import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image

# Load model once (for Lambda cold start optimization)
model = tf.keras.applications.MobileNetV2(weights="imagenet")

def lambda_handler(event, context):
    try:
        # Get base64-encoded image from request body
        body = json.loads(event["body"])
        img_data = base64.b64decode(body["image"])

        # Preprocess image
        img = Image.open(io.BytesIO(img_data)).resize((224, 224))
        img_array = image.img_to_array(img)
        img_array = tf.expand_dims(img_array, 0)
        img_array = preprocess_input(img_array)

        # Predict
        preds = model.predict(img_array)
        decoded = decode_predictions(preds, top=3)[0]
        
        results = [{"label": label, "description": desc, "probability": float(prob)}
                   for (label, desc, prob) in decoded]

        return {
            "statusCode": 200,
            "body": json.dumps({"predictions": results}),
            "headers": {"Content-Type": "application/json"}
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
