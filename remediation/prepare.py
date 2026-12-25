"""Render the week 3 request after read-only checks. Does not enable automation."""
import json
from pathlib import Path

RULE = "s3-bucket-versioning-enabled"


def prepare(config, s3, iam, ssm, bucket, manual_id):
    request = json.loads(Path(__file__).with_name("s3-remediation.json").read_text())
    item, = request
    rule, = config.describe_config_rules(ConfigRuleNames=[RULE])["ConfigRules"]
    scope = {"ComplianceResourceTypes": ["AWS::S3::Bucket"], "ComplianceResourceId": bucket}
    if rule.get("Scope") != scope or rule["Source"]["SourceIdentifier"] != "S3_BUCKET_VERSIONING_ENABLED":
        raise ValueError("Expected a rule scoped to one test bucket")
    if config.describe_remediation_configurations(ConfigRuleNames=[RULE])["RemediationConfigurations"]:
        raise ValueError("Existing remediation must be reviewed")
    tags = {t["Key"]: t["Value"] for t in s3.get_bucket_tagging(Bucket=bucket)["TagSet"]}
    if tags.get("Project") != "AWS-Config-Compliance" or tags.get("Environment") != "Lab" or not tags.get("Owner"):
        raise ValueError("Missing project tags")
    if s3.get_bucket_versioning(Bucket=bucket).get("Status") != "Enabled":
        raise ValueError("Versioning must be enabled before attaching remediation")
    result = config.get_compliance_details_by_config_rule(ConfigRuleName=RULE)
    row, = result["EvaluationResults"]
    target = row["EvaluationResultIdentifier"]["EvaluationResultQualifier"]
    if result.get("NextToken") or target["ResourceId"] != bucket or row["ComplianceType"] != "COMPLIANT":
        raise ValueError("Wait for a single compliant result")
    arn = iam.get_role(RoleName="LabRole")["Role"]["Arn"]
    manual = ssm.get_automation_execution(AutomationExecutionId=manual_id)["AutomationExecution"]
    params = {"BucketName": [bucket], "AutomationAssumeRole": [arn], "VersioningState": ["Enabled"]}
    if (manual["DocumentName"] != item["TargetId"] or manual["DocumentVersion"] != item["TargetVersion"]
            or manual["AutomationExecutionStatus"] != "Success" or manual["Parameters"] != params
            or row["ResultRecordedTime"] < manual["ExecutionEndTime"]):
        raise ValueError("Verify manual execution and fresh Config result")
    item["Parameters"]["AutomationAssumeRole"]["StaticValue"]["Values"] = [arn]
    return request


if __name__ == "__main__":
    import argparse
    import boto3

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bucket")
    parser.add_argument("manual_id")
    args = parser.parse_args()
    clients = [boto3.client(name, region_name="us-east-1") for name in ("config", "s3", "iam", "ssm")]
    print(json.dumps(prepare(*clients, args.bucket, args.manual_id), indent=2))
