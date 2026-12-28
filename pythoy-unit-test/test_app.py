import unittest
from app import app


class FlaskAppTest(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"GitHub Actions CI/CD Pipeline",
            response.data
        )

    def test_health_check(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Application is Healthy",
            response.data
        )


if __name__ == "__main__":
    unittest.main()