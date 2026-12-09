import unittest
from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)

    def test_predict_high(self):
        r = self.client.post("/predict", json={"features": [0.9, 0.8, 0.7]})
        self.assertEqual(r.get_json()["prediction"], 1)

    def test_predict_low(self):
        r = self.client.post("/predict", json={"features": [0.1, 0.2]})
        self.assertEqual(r.get_json()["prediction"], 0)


if __name__ == "__main__":
    unittest.main()