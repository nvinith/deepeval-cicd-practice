# DeepEval CI/CD Practice

Vinitha's practice repo: CRA (EU Cyber Resilience Act) secure-by-default
test cases checked with DeepEval, run automatically in GitHub Actions.

## What is inside
- `tests/test_cra_deepeval.py` — 5 DeepEval cases (TC-CRA-01 to 05):
  secure by default meaning, setup does not weaken security, reset
  restores safe settings, reset and user data, special-customer exception.
- `.github/workflows/deepeval.yml` — CI/CD pipeline.

## Pipeline (GitHub Actions)
On every push and pull request:
1. Check out code, set up Python 3.11.
2. Install dependencies from `requirements.txt`.
3. Check test files compile.
4. Run DeepEval tests — only if the `OPENAI_API_KEY` secret is set
   (DeepEval needs a judge model). Without the secret this step is
   skipped with a clear message, so the pipeline still passes.

## Run locally
```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your-key
deepeval test run tests/test_cra_deepeval.py
```

## Add the judge key in GitHub
Repo Settings → Secrets and variables → Actions → New repository secret
→ name `OPENAI_API_KEY`.

Pass mark: GEval Correctness score >= 0.7. Invented CRA rules or
deadlines must fail.
