import boto3
MODEL_ID = "au.anthropic.claude-haiku-4-5-20251001-v1:0"

client = boto3.client(service_name="bedrock-runtime", region_name="ap-southeast-2")


response = client.converse(
    modelId=MODEL_ID,
    messages=[{"role": "user", "content": [{"text": "Hi how are you? "}]}],
)

print(response["output"]["message"]["content"][0]["text"])
