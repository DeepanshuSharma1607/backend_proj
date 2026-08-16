from locust import HttpUser, task, constant
import uuid


class BooklyUser(HttpUser):

    wait_time = constant(0)

    def on_start(self):

        # Username must be <= 8 characters
        self.username = f"u{uuid.uuid4().hex[:7]}"
        self.email = f"load_{uuid.uuid4().hex[:8]}@example.com"

        # ---------------- SIGNUP ----------------
        response = self.client.post(
            "/api/v1/auth/signup",
            json={
                "firstname": "Load",
                "lastname": "Test",
                "username": self.username,
                "email": self.email,
                "password": "pass123",
            },
        )

        if response.status_code != 201:
            print("Signup failed:", response.text)
            self.stop()
            return

        # ---------------- LOGIN ----------------
        response = self.client.post(
            "/api/v1/auth/login",
            json={
                "email": self.email,
                "password": "pass123",
            },
        )

        if response.status_code != 200:
            print("Login failed:", response.text)
            self.stop()
            return

        access_token = response.json()["access_token"]

        self.headers = {
            "Authorization": f"Bearer {access_token}"
        }

    @task
    def get_books(self):

        self.client.get(
            "/api/v1/books/",
            headers=self.headers,
        )
        