import unittest

from app import app


class RouteSmokeTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_public_pages_render(self):
        for path in ("/", "/?page=2", "/login", "/register"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)

    def test_admin_pages_render_after_login(self):
        response = self.client.post(
            "/login",
            data={"username": "admin", "password": "123456"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)

        for path in ("/admin", "/admin/products", "/admin/orders", "/admin/categories"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)

    def test_dashboard_contains_trend_chart_canvases(self):
        self.client.post(
            "/login",
            data={"username": "admin", "password": "123456"},
            follow_redirects=True,
        )
        response = self.client.get("/admin")
        html = response.get_data(as_text=True)
        self.assertIn("dailyOrderChart", html)
        self.assertIn("dailyAmountChart", html)


if __name__ == "__main__":
    unittest.main()

