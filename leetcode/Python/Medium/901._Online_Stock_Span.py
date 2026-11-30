class StockSpanner:

    def __init__(self):
        self.monotone_stack = []
        
        

    def next(self, price: int) -> int:
        current_price_quote, current_price_span = price, 1

        while self.monotone_stack and self.monotone_stack[-1][0] <= current_price_quote:

            prev_price_quote, prev_price_span = self.monotone_stack.pop()

            current_price_span+=prev_price_span

        self.monotone_stack.append((current_price_quote, current_price_span))

        return current_price_span

        
# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)