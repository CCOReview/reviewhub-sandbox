# ReviewHub sandbox

This repository contains a small Python duration formatter and two manually triggered GitHub Actions workflows. Use synthetic examples only. Keep private code, credentials and service addresses out of commits, pull requests and logs.

## Test a change

1. Create a branch in this repository and open a pull request targeting `main`.
2. In [Sandbox CI](https://github.com/CCOReview/reviewhub-sandbox/actions/workflows/ci.yml), choose **Run workflow** and select the **pull request branch**. Run it again after updating the branch.
3. Verify that **Sandbox unit tests** passed on the latest head commit. This is the required check for merging.

The same tests run locally with Python 3.9 or later. They use the standard library and run offline.

```sh
python3 -m unittest discover -s tests -v
```

## Request a sandbox review

Use [Request sandbox review](https://github.com/CCOReview/reviewhub-sandbox/actions/workflows/pre-review.yml) on **main** and enter the number of an open pull request from this repository. The workflow reads the PR metadata, checks the repository and target branch, and submits the head and base commit IDs. It never checks out code from the pull request.

The `pre` environment must have the dedicated HTTPS gateway URL in `PRE_REVIEW_URL` and its scoped token in `PRE_CI_TOKEN`. Without those secrets the request stops before contacting the gateway. There is no default destination. Repeating an unchanged request reuses its identity.

A successful submission confirms a durable receipt. The review result is reported separately. Neither workflow runs on a push or when a pull request opens.

Each manual run sends the trusted Actions run ID and attempt as `retry_key`. Replaying that attempt reuses the receipt. Starting another run or rerunning the workflow asks the backend to verify the current title and description against the same snapshot.
