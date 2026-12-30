# PhishGuard: Python phishing-email ML API

**Status: production-oriented starter, NOT production-approved.** This is an extension of the MCA secondary-research project. It provides real Python training code, two ML pipelines, and an authenticated scoring API. No dataset, pretrained model, measured accuracy, or automatic mailbox actions are included.

## Architecture

`CSV (subject, body, label) -> TF-IDF -> Multinomial Naive Bayes / Random Forest -> model artifacts -> FastAPI /v1/predict -> review flag`

This initial version is **text-only**. It does not parse attachments, validate sender authentication, inspect actual URL destinations, or connect to Exchange Online. Those features should be added only after the baseline is evaluated.

## Local setup (Python 3.12 recommended)

1. Create a virtual environment and install `requirements-dev.txt`.
2. Supply an authorized, properly labeled CSV with columns `subject,body,label`; labels must be `phishing` or `legitimate`. Do **not** use private company mailboxes without authorization. Do not commit the CSV.
3. Train: `python train.py --csv your_labeled_emails.csv --output models`
4. Review the generated `models/*.json` confusion matrices and class metrics. **Do not deploy** if validation is weak or dataset is unrepresentative.
5. Set `API_KEY` to a long secret (at least 32 random bytes represented as a string), `MODEL_DIR=./models`, and optionally `PHISH_THRESHOLD=0.8`.
6. Start: `uvicorn app.main:app --host 127.0.0.1 --port 8000`
7. Score a message:

```bash
curl -X POST http://127.0.0.1:8000/v1/predict \
  -H "Content-Type: application/json" -H "X-API-Key: YOUR_LOCAL_SECRET" \
  -d '{"subject":"Account notice","body":"Please review your account","model":"naive_bayes"}'
```

The returned score is **not necessarily calibrated**. `flagged_for_review` is an analyst-review signal, never a deletion/quarantine command.

## Docker

After training and reviewing models, build with `docker build -t phishguard .`. Run with a trusted, read-only model directory mount and environment secrets:

```bash
docker run --rm -p 127.0.0.1:8000:8000 \
  -e API_KEY="YOUR_LONG_RANDOM_SECRET" -e MODEL_DIR=/app/models \
  -v "$(pwd)/models:/app/models:ro" phishguard
```

`GET /health/live` reports process liveness. `GET /health/ready` returns HTTP 503 until an API key and at least one trusted model are loaded. `POST /v1/predict` requires the `X-API-Key` header. API docs are disabled to reduce accidental exposure.

## Tests

Run `pytest -q`. Tests cover liveness, readiness without trained models, and missing authentication/configuration. Add integration, security, load and model-evaluation tests before live deployment.

## Production release gates

- [ ] Obtain a licensed, representative, current, consented dataset; label phishing vs legitimate consistently. No synthetic evaluation data.
- [ ] Separate training, validation and **time/campaign-held-out test** sets; eliminate near-duplicate leakage. Current trainer uses a stratified random holdout and is **not sufficient for final acceptance**.
- [ ] Evaluate both models on the same data: phishing precision/recall/F1, legitimate false-positive rate, PR curve, confidence calibration, latency, and drift.
- [ ] Choose and document a decision threshold based on business costs; require human review first.
- [ ] Use TLS, network isolation, a gateway with rate limits, secret rotation, RBAC, monitoring and audit controls. Do not log raw email content or credentials.
- [ ] Scan dependencies and images, pin reviewed versions/lockfile, run container as non-root, set CPU/memory limits and back up artifacts.
- [ ] Only load **trusted** joblib files from your controlled training pipeline. Loading untrusted pickle/joblib can execute code; keep train/serve dependency versions identical.
- [ ] Test abuse cases, huge inputs, malformed encodings, multilingual content, BEC without links, adversarial text and false positives.
- [ ] Deploy first in **shadow mode**, then analyst review, and only later consider mailbox actions after authorization and rollback planning.
- [ ] For Microsoft 365 integration, use approved Microsoft Graph permissions, least privilege, tenant admin consent and a separate audited integration service. Do not request full mailbox access merely to classify text.

## Limits

This is not an enterprise email security gateway, does not automatically retrain, has no rate limiter or external identity provider, and has not been evaluated on real emails here. It must not be advertised as a validated production phishing detector until the gates above pass.

## References

- scikit-learn pipelines: https://scikit-learn.org/stable/modules/compose.html
- scikit-learn model persistence security: https://scikit-learn.org/stable/model_persistence.html
- FastAPI containers: https://fastapi.tiangolo.com/deployment/docker/

## Dashboard + Microsoft 365 integration

The dashboard is served at `http://127.0.0.1:8000/` after starting the API. It uses the same scoring endpoint and does not store emails or API keys in browser storage. Do not expose it publicly without HTTPS and identity-aware reverse proxy authentication.

**Chosen labeled dataset:** [zefang-liu/phishing-email-dataset](https://huggingface.co/datasets/zefang-liu/phishing-email-dataset) (18.7k rows, `Email Text` and `Email Type`, reported LGPL-3.0 license). This is a real public dataset, not synthetic data. It has heterogeneous historical content and some potentially noisy labels. The downloader preserves the label mapping `Phishing Email -> phishing`, `Safe Email -> legitimate`. Review its license and provenance before commercial deployment.

On an internet-connected workstation, run:

```bash
python download_dataset.py --output data/phishing_emails.csv
python train.py --csv data/phishing_emails.csv --output models
```

**Important:** Dataset retrieval and actual model training could not be executed in the offline build environment. The archive contains working download/training code, not an already trained or production-validated model. Do not treat the random holdout metrics as proof of real-world protection.

For Microsoft 365, register a **public client** app in your own Microsoft Entra tenant, enable device-code/public-client flow, and grant delegated `Mail.Read` with organizational approval. Set `AZURE_TENANT_ID`, `AZURE_CLIENT_ID`, `API_KEY`, and optionally `PHISHGUARD_URL`. Install dev requirements, then run `python graph_review.py`. It prompts for interactive user sign-in, reads only the latest ten messages from the signed-in user's Inbox, submits subject/body to your **local** scoring API, and prints scores without altering mail. Use only on mailboxes you are authorized to inspect. This integration is an opt-in CLI companion to the web dashboard, not an unattended tenant-wide service.

For a browser-based Entra sign-in, add a confidential-client authorization-code flow, CSRF protection, encrypted session storage and per-user authorization before exposing Graph features inside the dashboard. Never put Graph access tokens in browser local storage or log them.

## GitHub-ready quick start (Windows PowerShell)

```powershell
cd C:\PhishGuard\phishguard
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
# Demo only: the included 128-row CSV is SYNTHETIC and must NOT be used to claim accuracy.
.\.venv\Scripts\python.exe train.py --csv sample_data\demo_emails.csv --output models
# Real data (requires internet):
.\.venv\Scripts\python.exe download_dataset.py --output data\phishing_emails.csv
.\.venv\Scripts\python.exe train.py --csv data\phishing_emails.csv --output models
$env:MODEL_DIR=(Resolve-Path .\models).Path
$env:API_KEY = (& .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(32))")
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/` and use the generated API key. The dataset is downloaded locally, not bundled or redistributed in this repository. **Do not commit the `data/` or `models/` directories.**

## GitHub publication

1. Create a new empty GitHub repository called `phishguard-ml`.
2. Extract this archive and open the `phishguard` directory.
3. Review the `.gitignore` and verify no personal email, passwords, tenant IDs or model files are tracked.
4. Run `git init`, `git add .`, `git commit -m "Initial PhishGuard ML app"`.
5. Add your GitHub remote and push your branch. Do not publish company-managed tenant data or tokens.
6. Enable branch protection, secret scanning and dependency alerts on GitHub.

The synthetic demo dataset is for exercising the code path only. It is not evidence of phishing detection effectiveness. The real dataset must be downloaded and its license reviewed independently.
