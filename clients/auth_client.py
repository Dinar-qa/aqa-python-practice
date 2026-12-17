class AuthClient:
    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url

    def login(self, payload):
        return self.session.post(f"{self.base_url}/auth/login", json=payload, timeout=10)

    def get_current_user(self, token=None):
        headers = None
        if token:
            headers = {"Authorization": f"Bearer {token}"}

        return self.session.get(f"{self.base_url}/auth/me", headers=headers, timeout=10)


