
import requests


class APIClient:

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.timeout = 15

    def get(self, endpoint):
        return self.session.get(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout
        )

    def post(self, endpoint, payload):
        return self.session.post(
            f"{self.base_url}{endpoint}",
            json=payload,
            timeout=self.timeout
        )

    def put(self, endpoint, payload, headers=None):
        return self.session.put(
            f"{self.base_url}{endpoint}",
            json=payload,
            headers=headers,
            timeout=self.timeout
        )

    def patch(self, endpoint, payload, headers=None):
        return self.session.patch(
            f"{self.base_url}{endpoint}",
            json=payload,
            headers=headers,
            timeout=self.timeout
        )

    def delete(self, endpoint, headers=None):
        return self.session.delete(
            f"{self.base_url}{endpoint}",
            headers=headers,
            timeout=self.timeout
        )

    def create_token(self, username, password):
        return self.session.post(
            f"{self.base_url}/auth",
            json={
                "username": username,
                "password": password
            },
            timeout=self.timeout
        )
