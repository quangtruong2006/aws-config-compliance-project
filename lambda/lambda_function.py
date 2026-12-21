"""AWS Config rule for the project tags on a security group."""

import json
import logging
import os
from datetime import datetime


LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(logging.INFO)

SECURITY_GROUP = "AWS::EC2::SecurityGroup"
TAG_KEYS = ("Project", "Owner")
ACTIVE_STATUSES = {"OK", "ResourceDiscovered"}
INACTIVE_STATUSES = {"ResourceDeleted", "ResourceDeletedNotRecorded", "ResourceNotRecorded"}


def evaluate_tags(tags, expected):
    """Compare both tag values exactly, with a short Config annotation."""
    if not isinstance(tags, dict) or not isinstance(expected, dict):
        raise ValueError("Tags and rule parameters must be objects")
    if any(not isinstance(expected.get(key), str) or not expected[key].strip() for key in TAG_KEYS):
        raise ValueError("Project and Owner rule parameters must be nonempty strings")

    issues = []
    for key in TAG_KEYS:
        if key not in tags:
            issues.append(f"Missing {key}")
        elif tags[key] != expected[key]:
            issues.append(f"Incorrect {key}")

    if issues:
        return "NON_COMPLIANT", ", ".join(issues)
    return "COMPLIANT", "Project and Owner match the rule parameters"


def capture_time(value):
    timestamp = value if isinstance(value, datetime) else datetime.fromisoformat(value)
    if timestamp.utcoffset() is None:
        raise ValueError("Configuration capture time must include a UTC offset")
    return timestamp


def evaluate_event(event, config_client, *, test_mode=False):
    invocation = json.loads(event["invokingEvent"])
    message_type = invocation["messageType"]
    oversized = message_type == "OversizedConfigurationItemChangeNotification"
    if not oversized and message_type != "ConfigurationItemChangeNotification":
        raise ValueError("Unsupported AWS Config notification type")

    item = invocation["configurationItemSummary" if oversized else "configurationItem"]
    resource_type = item["resourceType"]
    resource_id = item["resourceId"]
    timestamp = capture_time(item["configurationItemCaptureTime"])
    status = item["configurationItemStatus"]

    if event.get("eventLeftScope") is True or resource_type != SECURITY_GROUP or status in INACTIVE_STATUSES:
        compliance, note = "NOT_APPLICABLE", "Resource is outside the scope of tag evaluation"
    else:
        if status not in ACTIVE_STATUSES:
            raise ValueError("Unsupported configuration item status")

        if oversized:
            history = config_client.get_resource_config_history(
                resourceType=resource_type,
                resourceId=resource_id,
                laterTime=timestamp,
                chronologicalOrder="Reverse",
                limit=1,
            )["configurationItems"]
            if not history or capture_time(history[0]["configurationItemCaptureTime"]) != timestamp:
                raise RuntimeError("The configuration item for this notification was not found")
            item = history[0]

        parameters = json.loads(event["ruleParameters"])
        compliance, note = evaluate_tags(item.get("tags", {}), parameters)

    evaluation = {
        "ComplianceResourceType": resource_type,
        "ComplianceResourceId": resource_id,
        "ComplianceType": compliance,
        "OrderingTimestamp": timestamp,
        "Annotation": note,
    }
    token = event["resultToken"]
    if not isinstance(token, str) or not token.strip():
        raise ValueError("Missing AWS Config result token")

    response = config_client.put_evaluations(
        Evaluations=[evaluation], ResultToken=token, TestMode=test_mode
    )
    if response.get("FailedEvaluations"):
        raise RuntimeError("AWS Config rejected the tag evaluation")

    LOGGER.info("Evaluated %s %s: %s", resource_type, resource_id, compliance)
    return {"resourceId": resource_id, "complianceType": compliance}


def lambda_handler(event, context):
    import boto3

    test_mode = os.environ.get("CONFIG_EVALUATION_TEST_MODE") == "true"
    return evaluate_event(event, boto3.client("config"), test_mode=test_mode)
