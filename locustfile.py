from locust import HttpUser, task, between
import uuid


class BooklyUser(HttpUser):

    wait_time = between(1, 2)

    def on_start(self):

        # Username MUST be <= 8 characters
        self.username = f"u{uuid.uuid4().hex[:7]}"
        self.email = f"load_{uuid.uuid4().hex[:8]}@example.com"

        # ---------------- SIGNUP ----------------
        signup_response = self.client.post(
            "/api/v1/auth/signup",
            json={
                "firstname": "Load",
                "lastname": "Test",
                "username": self.username,
                "email": self.email,
                "password": "pass123",
            },
        )

        if signup_response.status_code != 201:
            print("Signup failed:", signup_response.text)
            self.stop()
            return

        # ---------------- LOGIN ----------------
        login_response = self.client.post(
            "/api/v1/auth/login",
            json={
                "email": self.email,
                "password": "pass123",
            },
        )

        if login_response.status_code != 200:
            print("Login failed:", login_response.text)
            self.stop()
            return

        self.access_token = login_response.json()["access_token"]

        self.headers = {
            "Authorization": f"Bearer {self.access_token}"
        }

    @task
    def get_books(self):

        self.client.get(
            "/api/v1/books/",
            headers=self.headers,
        )