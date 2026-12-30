from fastapi.testclient import TestClient
from app.main import app

def test_liveness():
    with TestClient(app) as client:
        assert client.get('/health/live').json() == {'status': 'alive'}

def test_not_ready_without_models():
    with TestClient(app) as client:
        assert client.get('/health/ready').status_code == 503

def test_auth_or_configuration_required():
    with TestClient(app) as client:
        assert client.post('/v1/predict', json={'subject': 'hello'}).status_code in (401, 503)
