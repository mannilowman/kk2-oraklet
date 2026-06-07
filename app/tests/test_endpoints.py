from fastapi.testclient import TestClient
from app.main import app
import io

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_upload_valid_csv():
    csv_content = b"namn,alder,stad\nAnna,25,Stockholm\nBjorn,30,Goteborg"
    response = client.post(
        "/data/upload",
        files={"file": ("test.csv", io.BytesIO(csv_content), "text/csv")}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["rows"] == 2
    assert "namn" in data["columns"]
    assert "alder" in data["columns"]


def test_upload_invalid_file_type():
    response = client.post(
        "/data/upload",
        files={"file": ("test.txt", io.BytesIO(b"hello"), "text/plain")}
    )
    assert response.status_code == 400


def test_stats_without_dataset():
    from app.data import data_service
    data_service.clear()
    response = client.get("/data/stats")
    assert response.status_code == 404


def test_stats_with_dataset():
    csv_content = b"namn,alder\nAnna,25\nBjorn,30"
    client.post(
        "/data/upload",
        files={"file": ("test.csv", io.BytesIO(csv_content), "text/csv")}
    )
    response = client.get("/data/stats")
    assert response.status_code == 200
    assert "stats" in response.json()


def test_ask_without_dataset():
    from app.data import data_service
    data_service.clear()
    response = client.post(
        "/ai/ask",
        json={"question": "Vad är medelvärdet?"}
    )
    assert response.status_code == 400