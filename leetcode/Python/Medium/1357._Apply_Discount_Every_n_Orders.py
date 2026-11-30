class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.prices = prices
        self.count = 0
        self.dic = {}

        for i, j in enumerate(products):
            self.dic[j] = i
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count+=1
        total = 0

        for i in range(len(product)):
            total+=(amount[i] * self.prices[self.dic[product[i]]])

        if self.count % self.n == 0:
            total = total * ((100 - self.discount) / 100)

        return total
        

obj = Cashier(3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100])
print(obj.getBill([1,2], [1,2]))
print(obj.getBill([3,7],[10,10]))
print(obj.getBill([1,2,3,4,5,6,7],[1,1,1,1,1,1,1]))


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)