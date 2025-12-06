# Create a class called oreder which stores item and its price. Use Dunder function __gt__() to convey that: 
# order1> order2 if price of order1>price of order2

class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price
        
    def __gt__(self, newOrder):
        return self.price > newOrder.price
            
order1 = Order("mango", 350)
order2 = Order("banana", 180)
print(order1>order2)