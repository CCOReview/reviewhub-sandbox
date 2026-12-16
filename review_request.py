"""Submit an open, same-repository PR to the sandbox review gateway."""

import hashlib
import http.client
import json
import os
import re
import sys
from urllib.parse import urlsplit

REPOSITORY = "CCOReview/reviewhub-sandbox"
REPOSITORY_ID = 1497664859
OWNER_ID = 369388340


def request(host, path, token, payload=None):
    """Use a single HTTPS request. Never forward credentials on redirects."""
    headers = {"Authorization": "Bearer " + token, "User-Agent": "ccoreview-sandbox"}
    body = None
    if payload is not None:
        body = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    conn = http.client.HTTPSConnection(host, timeout=20)
    try:
        conn.request("POST" if body else "GET", path, body, headers)
        response = conn.getresponse()
        if response.status not in ((200, 202) if body else (200,)):
            raise RuntimeError("Unexpected HTTP status")
        raw = response.read(1_048_577)
        if len(raw) > 1_048_576:
            raise ValueError("Oversized response")
        result = json.loads(raw)
        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object")
        return result
    finally:
        conn.close()


def snapshot(pr, number):
    if pr["state"] != "open" or type(pr["number"]) is not int or pr["number"] != number:
        raise ValueError("Expected an open pull request")
    for ref in (pr["base"], pr["head"]):
        repo = ref["repo"]
        if (
            repo["id"] != REPOSITORY_ID
            or repo["owner"]["id"] != OWNER_ID
            or repo["full_name"] != REPOSITORY
            or not re.fullmatch("[0-9a-f]{40}", ref["sha"])
        ):
            raise ValueError("Unexpected repository or commit")
    if pr["base"]["ref"] != "main":
        raise ValueError("Expected main as the base branch")
    identity = {
        "repository": REPOSITORY.lower(),
        "pull_number": number,
        "base_ref": "main",
        "base_sha": pr["base"]["sha"],
        "head_sha": pr["head"]["sha"],
    }
    canonical = json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()
    return dict(
        identity,
        schema="ocr-ci/v1",
        request_id="ocr-ci-" + hashlib.sha256(canonical).hexdigest(),
    )


def submit(env):
    if (
        env["GITHUB_REPOSITORY"] != REPOSITORY
        or env["GITHUB_REF"] != "refs/heads/main"
        or env["GITHUB_EVENT_NAME"] != "workflow_dispatch"
    ):
        raise ValueError("Unexpected workflow source")
    url = urlsplit(env["PRE_REVIEW_URL"])
    if (
        url.scheme != "https"
        or not url.hostname
        or url.username is not None
        or url.query
        or url.fragment
        or not url.path.startswith("/")
        or not env["PRE_CI_TOKEN"].strip()
        or not env["GH_TOKEN"].strip()
    ):
        raise ValueError("Missing or invalid environment settings")
    if not re.fullmatch("[1-9][0-9]{0,8}", env["PR_NUMBER"]):
        raise ValueError("Invalid pull request number")
    # Every dispatch here is manual. Transport retries of this attempt must
    # share a key, even when an earlier POST was accepted but its ACK was lost.
    run_id, attempt = env.get("GITHUB_RUN_ID", ""), env.get("GITHUB_RUN_ATTEMPT", "")
    if not all(re.fullmatch("[1-9][0-9]*", part) for part in (run_id, attempt)):
        raise ValueError("Invalid workflow run")
    retry_key = f"{run_id}:{attempt}"
    if len(retry_key) > 80:
        raise ValueError("Invalid workflow run")
    number = int(env["PR_NUMBER"])
    pr = request(
        "api.github.com", f"/repos/{REPOSITORY}/pulls/{number}", env["GH_TOKEN"]
    )
    identity = snapshot(pr, number)
    result = request(
        url.netloc, url.path, env["PRE_CI_TOKEN"],
        dict(identity, route="direct", retry_key=retry_key),
    )
    for key, value in identity.items():
        if type(result[key]) is not type(value) or result[key] != value:
            raise ValueError("Receipt mismatch")
    if (
        result["contract_version"] != 2
        or result.get("retry_key") != retry_key
        or result["durable"] is not True
        or result["scheduler"] != "backend"
        or result["acceptance"] != "accepted"
        or not isinstance(result["task_id"], str)
        or not result["task_id"].strip()
        or result["state"]
        not in {"accepted", "dispatching", "queued", "running", "retrying", "complete"}
    ):
        raise ValueError("Review was not accepted for processing")
    print(f"Backend receipt verified for PR #{number} at {identity['head_sha'][:12]}.")
    print("Check the separate review status for the verdict.")


if __name__ == "__main__":
    try:
        submit(os.environ)
    except (
        KeyError,
        ValueError,
        TypeError,
        OSError,
        RuntimeError,
        http.client.HTTPException,
    ):
        # Public logs must not include the service URL, token or response body.
        sys.exit(
            "Review not confirmed. Check the pre environment, PR scope and gateway receipt."
        )
