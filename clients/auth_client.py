from clients.base_client import BaseClient


class AuthClient(BaseClient):

    def login(self, payload):
        return self._request("POST", "/auth/login", json=payload)

    def get_current_user(self, token=None):
        headers = None
        if token:
            headers = {"Authorization": f"Bearer {token}"}

        return self._request("GET", "/auth/me", headers=headers)
