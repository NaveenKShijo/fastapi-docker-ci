# pytest autodiscover test files by looking for files named:
# test_*.py or *_test.py 

from fastapi.testclient import TestClient 
from main import app

client = TestClient(app)

# test functions need to be prefixed with 'test_'
def test_first():
    response = client.get("/intro")
    assert response.status_code == 200
    