class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.product_prices = {products[i]: prices[i] for i in range(len(products))}
        self.customer_count = 0
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        subtotal = sum(self.product_prices[product[i]] * amount[i] for i in range(len(product)))
        if self.customer_count % self.n == 0:
            subtotal = subtotal * (100 - self.discount) / 100  
        return float(subtotal)