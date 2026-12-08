from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

good_flight = {
    "source_city": "Delhi",
    "destination_city": "Mumbai",
    "departure_time": "Morning",
    "arrival_time": "Evening",
    "stops": "zero",
    "class": "Economy",
    "duration": 2.5,
    "days_left": 15,
}

def test_same_source_and_destination():
    flight = dict(good_flight)
    flight["destination_city"] = "Delhi"
    assert client.post("/predict", json=flight).status_code == 422

def test_days_left_zero():
    flight = dict(good_flight)
    flight["days_left"] = 0
    assert client.post("/predict", json=flight).status_code == 422

def test_days_left_fifty():
    flight = dict(good_flight)
    flight["days_left"] = 50
    assert client.post("/predict", json=flight).status_code == 422

def test_unknown_city():
    flight = dict(good_flight)
    flight["source_city"] = "Paris"
    assert client.post("/predict", json=flight).status_code == 422

def test_model_fare_is_positive():
    response = client.get("/model-fare", params={
        "airline": "Indigo", "source_city": "Delhi",
        "destination_city": "Mumbai", "travel_class": "Economy",
        "departure_time": "Morning", "stops": "zero", "days_left": 15,
    })
    assert response.status_code == 200
    assert response.json()["model_fare"] > 0

def test_revenue_profit_breakeven():
    fare, seats, cost = 5000, 120, 400000
    assert fare * seats == 600000
    assert fare * seats - cost == 200000
    assert cost / fare == 80