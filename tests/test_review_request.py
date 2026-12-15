import unittest
from unittest.mock import patch

import review_request as client


def pull():
    repo = {
        "id": client.REPOSITORY_ID,
        "owner": {"id": client.OWNER_ID},
        "full_name": client.REPOSITORY,
    }
    return {
        "state": "open",
        "number": 7,
        "base": {"repo": repo, "ref": "main", "sha": "a" * 40},
        "head": {"repo": repo.copy(), "ref": "example", "sha": "b" * 40},
    }


class ReviewRequestTest(unittest.TestCase):
    def setUp(self):
        self.env = {
            "GITHUB_REPOSITORY": client.REPOSITORY,
            "GITHUB_REF": "refs/heads/main",
            "GITHUB_EVENT_NAME": "workflow_dispatch",
            "PR_NUMBER": "7",
            "GH_TOKEN": "fixture-read",
            "PRE_CI_TOKEN": "fixture-submit",
            "PRE_REVIEW_URL": "https://example.invalid/submit",
        }
        self.receipt = dict(
            client.snapshot(pull(), 7),
            contract_version=2,
            durable=True,
            acceptance="accepted",
            scheduler="backend",
            task_id="one",
            state="accepted",
        )

    @patch("review_request.request")
    def test_repeated_snapshot_has_same_request_id(self, request):
        request.side_effect = [pull(), self.receipt, pull(), self.receipt]
        with patch("builtins.print"):
            client.submit(self.env)
            client.submit(self.env)
        self.assertEqual(request.call_args_list[1], request.call_args_list[3])
        self.assertEqual(
            request.call_args.args[:3], ("example.invalid", "/submit", "fixture-submit")
        )
        self.assertEqual(
            request.call_args.args[3]["request_id"],
            "ocr-ci-9152a45f1828c396092006ef449426dfaf6839b9cd1810636265c408106dafa5",
        )
        self.assertEqual(request.call_args_list[0].args[0], "api.github.com")

    @patch("review_request.request")
    def test_invalid_configuration_never_calls_out(self, request):
        for key, value in [
            ("PRE_CI_TOKEN", ""),
            ("PRE_REVIEW_URL", ""),
            ("PRE_REVIEW_URL", "http://example.invalid/test"),
            ("GITHUB_REPOSITORY", "example/other"),
            ("GITHUB_REF", "refs/heads/other"),
            ("PR_NUMBER", "../1"),
            ("GITHUB_EVENT_NAME", "push"),
        ]:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                client.submit({**self.env, key: value})
        request.assert_not_called()

    @patch("review_request.request")
    def test_out_of_scope_changes_are_never_sent(self, request):
        for mutate in [
            lambda p: p.update(state="closed"),
            lambda p: p.update(number=8),
            lambda p: p["head"]["repo"].update(id=12),
            lambda p: p["base"].update(ref="other"),
            lambda p: p["base"]["repo"]["owner"].update(id=99),
            lambda p: p["head"].update(sha="bad"),
        ]:
            pr = pull()
            mutate(pr)
            request.reset_mock()
            request.return_value = pr
            with self.assertRaises(ValueError):
                client.submit(self.env)
            self.assertEqual(request.call_count, 1)

    @patch("review_request.request")
    def test_inconsistent_or_skipped_receipts_fail(self, request):
        for change in [
            dict(durable=False),
            dict(head_sha="c" * 40),
            dict(state="skipped"),
            dict(task_id=""),
            dict(request_id="wrong"),
            dict(state="failed"),
        ]:
            request.side_effect = [pull(), dict(self.receipt, **change)]
            with self.subTest(change=change), self.assertRaises(ValueError):
                client.submit(self.env)
