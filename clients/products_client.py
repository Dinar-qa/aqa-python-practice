class ProductsClient:
    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url

    def get_product(self, product_id):
        return self.session.get(f"{self.base_url}/products/{product_id}", timeout=10)

    def create_product(self, payload):
        return self.session.post(f"{self.base_url}/products/add", json=payload, timeout=10)

    def update_product(self, product_id, payload):
        return self.session.put(f"{self.base_url}/products/{product_id}", json=payload, timeout=10)

    def delete_product(self, product_id):
        return self.session.delete(f"{self.base_url}/products/{product_id}", timeout=10)
