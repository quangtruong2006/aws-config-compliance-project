import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lambda"))
from lambda_function import evaluate_event


class TagRuleTest(unittest.TestCase):
    def setUp(self):
        fixture = Path(__file__).with_name("fixtures") / "security-group-change.json"
        self.event = json.loads(fixture.read_text(encoding="utf-8"))
        self.invocation = json.loads(self.event["invokingEvent"])
        self.item = self.invocation["configurationItem"]
        self.client = Mock()
        self.client.put_evaluations.return_value = {"FailedEvaluations": []}

    def evaluate(self):
        self.event["invokingEvent"] = json.dumps(self.invocation)
        return evaluate_event(self.event, self.client)

    def test_compliant_evaluation_sends_real_event_fields(self):
        result = self.evaluate()
        self.assertEqual(result, {"resourceId": self.item["resourceId"], "complianceType": "COMPLIANT"})
        self.client.put_evaluations.assert_called_once_with(
            ResultToken=self.event["resultToken"],
            TestMode=False,
            Evaluations=[{
                "ComplianceResourceId": self.item["resourceId"],
                "ComplianceResourceType": self.item["resourceType"],
                "ComplianceType": "COMPLIANT",
                "OrderingTimestamp": datetime(2026, 12, 21, 3, tzinfo=timezone.utc),
                "Annotation": "Project and Owner match the rule parameters",
            }],
        )

    def test_standalone_test_mode_is_explicit(self):
        evaluate_event(self.event, self.client, test_mode=True)
        self.assertIs(self.client.put_evaluations.call_args.kwargs["TestMode"], True)

    def test_missing_and_incorrect_values(self):
        self.item["tags"] = {"Project": "other-project"}
        self.assertEqual(self.evaluate()["complianceType"], "NON_COMPLIANT")
        evaluation = self.client.put_evaluations.call_args.kwargs["Evaluations"][0]
        self.assertEqual(evaluation["Annotation"], "Incorrect Project, Missing Owner")

    def test_entire_tags_field_missing(self):
        del self.item["tags"]
        self.assertEqual(self.evaluate()["complianceType"], "NON_COMPLIANT")

    def test_out_of_scope_or_deleted(self):
        for field, value in (
            ("configurationItemStatus", "ResourceDeleted"),
            ("configurationItemStatus", "ResourceDeletedNotRecorded"),
            ("resourceType", "AWS::S3::Bucket"),
            ("eventLeftScope", True),
        ):
            with self.subTest(field=field, value=value):
                target = self.event if field == "eventLeftScope" else self.item
                previous = target[field]
                target[field] = value
                self.assertEqual(self.evaluate()["complianceType"], "NOT_APPLICABLE")
                target[field] = previous

    def test_invalid_parameter_does_not_publish_compliance(self):
        self.event["ruleParameters"] = '{"Project":"AWS-Config-Compliance"}'
        with self.assertRaisesRegex(ValueError, "Owner rule parameters"):
            self.evaluate()
        self.client.put_evaluations.assert_not_called()

    def test_missing_token_does_not_publish_compliance(self):
        self.event["resultToken"] = ""
        with self.assertRaisesRegex(ValueError, "result token"):
            self.evaluate()
        self.client.put_evaluations.assert_not_called()

    def test_oversized_notification_uses_matching_history(self):
        summary = self.item.copy()
        del summary["tags"]
        self.invocation = {
            "messageType": "OversizedConfigurationItemChangeNotification",
            "configurationItemSummary": summary,
        }
        self.client.get_resource_config_history.return_value = {"configurationItems": [self.item]}
        self.assertEqual(self.evaluate()["complianceType"], "COMPLIANT")
        self.client.get_resource_config_history.assert_called_once_with(
            resourceType=self.item["resourceType"],
            resourceId=self.item["resourceId"],
            laterTime=datetime(2026, 12, 21, 3, tzinfo=timezone.utc),
            chronologicalOrder="Reverse",
            limit=1,
        )

    def test_oversized_notification_rejects_older_history(self):
        self.invocation = {
            "messageType": "OversizedConfigurationItemChangeNotification",
            "configurationItemSummary": self.item,
        }
        older_item = self.item | {"configurationItemCaptureTime": "2026-12-21T02:59:00Z"}
        self.client.get_resource_config_history.return_value = {"configurationItems": [older_item]}
        with self.assertRaisesRegex(RuntimeError, "was not found"):
            self.evaluate()
        self.client.put_evaluations.assert_not_called()

    def test_failed_evaluation_is_reported_as_error(self):
        self.client.put_evaluations.return_value = {"FailedEvaluations": [{}]}
        with self.assertRaisesRegex(RuntimeError, "rejected"):
            self.evaluate()


if __name__ == "__main__":
    unittest.main()
