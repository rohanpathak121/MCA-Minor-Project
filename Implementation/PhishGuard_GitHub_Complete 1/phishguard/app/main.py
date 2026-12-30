"""Read-only phishing scoring API. Never performs mailbox actions."""
import json
import os
from pathlib import Path
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel, Field
import joblib
from fastapi.responses import FileResponse

MODEL_DIR = Path(os.getenv('MODEL_DIR', 'models'))
MODELS = {}
METADATA = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Only load models created and reviewed by your trusted training pipeline.
    for name in ('naive_bayes', 'random_forest'):
        file = MODEL_DIR / (name + '.joblib')
        meta = MODEL_DIR / (name + '.json')
        if file.exists() and meta.exists():
            MODELS[name] = joblib.load(file)
            METADATA[name] = json.loads(meta.read_text(encoding='utf-8'))
    yield
    MODELS.clear()
    METADATA.clear()

app = FastAPI(title='PhishGuard ML API', version='0.1.0', lifespan=lifespan,
              docs_url=None, redoc_url=None, openapi_url=None)

class EmailInput(BaseModel):
    subject: str = Field(default='', max_length=1000)
    body: str = Field(default='', max_length=50000)
    model: str = Field(default='naive_bayes', pattern='^(naive_bayes|random_forest)$')


def require_key(x_api_key: str | None = Header(default=None)):
    expected = os.getenv('API_KEY')
    if not expected:
        raise HTTPException(status_code=503, detail='API_KEY not configured')
    import hmac
    if not x_api_key or not hmac.compare_digest(x_api_key, expected):
        raise HTTPException(status_code=401, detail='Unauthorized')

@app.get('/health/live')
def live():
    return {'status': 'alive'}

@app.get('/health/ready')
def ready():
    if not MODELS or not os.getenv('API_KEY'):
        raise HTTPException(status_code=503, detail='Not ready: missing model or API key')
    return {'status': 'ready', 'models': sorted(MODELS)}

@app.post('/v1/predict', dependencies=[Depends(require_key)])
def predict(email: EmailInput):
    if not email.subject.strip() and not email.body.strip():
        raise HTTPException(status_code=422, detail='Subject or body required')
    if email.model not in MODELS:
        raise HTTPException(status_code=503, detail='Requested model is not trained/loaded')
    text = (email.subject + '\n' + email.body).strip()
    model = MODELS[email.model]
    probability = float(model.predict_proba([text])[0][list(model.classes_).index(1)])
    threshold = float(os.getenv('PHISH_THRESHOLD', '0.8'))
    if not 0 < threshold < 1:
        raise HTTPException(status_code=503, detail='Invalid threshold configuration')
    return {'model': email.model, 'phishing_score': round(probability, 4),
            'flagged_for_review': probability >= threshold, 'threshold': threshold,
            'model_version': METADATA[email.model].get('trained_at'),
            'advice': 'Review only; do not automatically quarantine or delete email.'}

@app.get('/')
def dashboard():
    return FileResponse(Path(__file__).resolve().parent.parent / 'web' / 'index.html')
