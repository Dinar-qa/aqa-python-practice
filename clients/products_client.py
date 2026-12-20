from clients.base_client import BaseClient


class ProductsClient(BaseClient):

    def get_product(self, product_id):
        return self._request("GET", f"/products/{product_id}")

    def create_product(self, payload):
        return self._request("POST", "/products/add", json=payload)

    def update_product(self, product_id, payload):
        return self._request("PUT", f"/products/{product_id}", json=payload)

    def delete_product(self, product_id):
        return self._request("DELETE", f"/products/{product_id}")

    def get_products(self, params=None):
        return self._request("GET", "/products", params=params)