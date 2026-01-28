
import json
from typing import Dict, Any
import boto3
from src.app.config.settings import settings

class AwsStepFunctions:
    def __init__(self):
        self.client = boto3.client("stepfunctions", region_name=settings.aws_region)
        self.state_machine_arn = settings.step_function_arn

    def start_payment_workflow(self, input_payload: Dict[str, Any]) -> Dict[str, Any]:
        response = self.client.start_execution(
            stateMachineArn=self.state_machine_arn,
            input=json.dumps(input_payload),
        )
        return response
