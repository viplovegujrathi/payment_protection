
"""
Sample: Create and invoke an Amazon Bedrock Agent with custom orchestration.
Requires boto3 and Bedrock Agents enabled in your account.
"""
import os
import boto3

REGION = os.environ.get("AWS_REGION", "us-east-1")

def create_agent():
    client = boto3.client("bedrock-agents", region_name=REGION)
    resp = client.create_agent(
        agentName="PaymentProtectionAgent",
        description="Multi-agent payment protection with custom orchestration",
        foundationModel="amazon.nova-lite-v1:0",
        instruction="You are a payment protection agent. Delegate to tools for risk scoring, auth, and routing."
    )
    return resp

def invoke_agent(agent_id: str, input_text: str):
    runtime = boto3.client("bedrock-agents-runtime", region_name=REGION)
    resp = runtime.invoke_agent(agentId=agent_id, inputText=input_text, enableTrace=True)
    return resp

if __name__ == "__main__":
    print("Configure IAM permissions and Bedrock Agents before running.")
