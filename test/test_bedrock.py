import boto3
from dotenv import load_dotenv
import os
load_dotenv()

# 1. List available foundation models
# mgmt = boto3.client("bedrock", region_name="us-east-1")
# models = mgmt.list_foundation_models()["modelSummaries"]
# print(models)


# # 2. Invoke a model with the Converse API
# runtime = boto3.client(
#     "bedrock-runtime",
#     region_name="us-east-1",
#     aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
#     aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY")
# )
# response = runtime.converse(
#     modelId="us.openai.gpt-6-astra",
#     messages=[
#         {
#             "role": "user",
#             "content": [{"text": "Give me a two-sentence summary of Boto3."}],
#         }
#     ],
# )
# print(response)

import boto3
from botocore.exceptions import ClientError

REGION = "ap-south-2"

bedrock = boto3.client(
    "bedrock-runtime",
    region_name=REGION
)

MODEL_ID = "in.anthropic.claude-sonnet-5"

try:
    response = bedrock.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [
                    {"text": "Hello, explain Amazon Bedrock in simple words."}
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 200,
            "temperature": 0.7
        }
    )

    print(response["output"]["message"]["content"][0]["text"])

except ClientError as e:
    print("Error Code:", e.response["Error"]["Code"])
    print("Error Message:", e.response["Error"]["Message"])
    print("Request ID:", e.response["ResponseMetadata"].get("RequestId"))
