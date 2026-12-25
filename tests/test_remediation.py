import unittest
from unittest.mock import Mock

from remediation.prepare import RULE, prepare


class TestRemediation(unittest.TestCase):
    def setUp(self):
        self.aws = Mock()
        self.scope = {"ComplianceResourceTypes": ["AWS::S3::Bucket"], "ComplianceResourceId": "test"}
        self.aws.describe_config_rules.return_value = {"ConfigRules": [
            {"Scope": self.scope, "Source": {"SourceIdentifier": "S3_BUCKET_VERSIONING_ENABLED"}}]}
        self.aws.describe_remediation_configurations.return_value = {"RemediationConfigurations": []}
        self.aws.get_bucket_tagging.return_value = {"TagSet": [
            {"Key": "Project", "Value": "AWS-Config-Compliance"},
            {"Key": "Environment", "Value": "Lab"}, {"Key": "Owner", "Value": "student"}]}
        self.aws.get_bucket_versioning.return_value = {"Status": "Enabled"}
        self.row = {"EvaluationResultIdentifier": {"EvaluationResultQualifier": {"ResourceId": "test"}},
                    "ComplianceType": "COMPLIANT", "ResultRecordedTime": 5}
        self.aws.get_compliance_details_by_config_rule.return_value = {"EvaluationResults": [self.row]}
        self.aws.get_role.return_value = {"Role": {"Arn": "lab"}}
        self.run_data = {"DocumentName": "AWS-ConfigureS3BucketVersioning", "DocumentVersion": "1",
                         "AutomationExecutionStatus": "Success", "ExecutionEndTime": 4,
                         "Parameters": {"BucketName": ["test"], "AutomationAssumeRole": ["lab"],
                                        "VersioningState": ["Enabled"]}}
        self.aws.get_automation_execution.return_value = {"AutomationExecution": self.run_data}

    def render(self):
        return prepare(self.aws, self.aws, self.aws, self.aws, "test", "manual")

    def test_single_target(self):
        item, = self.render()
        self.assertEqual(item["ConfigRuleName"], RULE)
        self.assertTrue(item["Automatic"])
        self.assertEqual(item["Parameters"]["BucketName"]["ResourceValue"]["Value"], "RESOURCE_ID")
        self.assertEqual(item["Parameters"]["AutomationAssumeRole"]["StaticValue"]["Values"], ["lab"])
        self.aws.put_remediation_configurations.assert_not_called()

    def test_unscoped(self):
        self.scope.pop("ComplianceResourceId")
        self.assertRaises(ValueError, self.render)

    def test_stale(self):
        self.row["ResultRecordedTime"] = 1
        self.assertRaises(ValueError, self.render)

    def test_failed_manual(self):
        self.run_data["AutomationExecutionStatus"] = "Failed"
        self.assertRaises(ValueError, self.render)

    def test_wrong_bucket(self):
        self.run_data["Parameters"]["BucketName"] = ["another"]
        self.assertRaises(ValueError, self.render)

    def test_existing_remediation(self):
        self.aws.describe_remediation_configurations.return_value["RemediationConfigurations"].append({})
        self.assertRaises(ValueError, self.render)

    def test_not_compliant(self):
        self.row["ComplianceType"] = "NON_COMPLIANT"
        self.assertRaises(ValueError, self.render)
