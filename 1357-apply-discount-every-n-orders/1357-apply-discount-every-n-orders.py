class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = (100 - discount) / 100
        self.prices = {x: y for x, y in zip(products, prices)}
        self.customer_ind = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_ind += 1
        bill =  sum([self.prices[pr] * am for pr, am in zip(product, amount)])
        if self.customer_ind % self.n:
            return bill
        else:
            return bill * self.discount 


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)