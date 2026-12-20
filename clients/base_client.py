import allure


class BaseClient:
    def __init__(self, session, base_url, timeout=10):
        self.session = session
        self.base_url = base_url
        self.timeout = timeout

    def _request(self, method, path, params=None, json=None, headers=None):
        url = f"{self.base_url}{path}"
        response = self.session.request(
            method=method,
            url=url,
            params=params,
            json=json,
            headers=headers,
            timeout=self.timeout
        )

        allure.attach(
            body=(
                f"URL: {method} {response.url}\n"
                f"Request JSON: {json}\n"
                f"Status: {response.status_code}\n"
                f"Response: {response.text}"
            ),
            name=f"{method} {path} [{response.status_code}]",
            attachment_type=allure.attachment_type.TEXT,
        )

        return response
