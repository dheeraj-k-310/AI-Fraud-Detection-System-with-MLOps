from app.main import health, home, predict, ui_home
from app.schema import TransactionInput
from app.ui import get_home_page


def test_home():
    response = home()
    assert response["message"] == "Fraud Detection API is running"


def test_health():
    response = health()
    assert response["status"] == "ok"


def test_ui_page():
    html = get_home_page()
    assert "<title>Fraud Detection Dashboard</title>" in html
    assert "Predict Risk" in html


def test_ui_route():
    response = ui_home()
    assert response.status_code == 200
    assert "text/html" in response.media_type


def test_predict():
    transaction = TransactionInput(
        amount=7000,
        transaction_time=2,
        location_change=1,
        device_change=1,
        failed_attempts=4,
    )
    response = predict(transaction)
    assert response.prediction in {"Fraud", "Not Fraud"}
    assert 0.0 <= response.fraud_probability <= 1.0
