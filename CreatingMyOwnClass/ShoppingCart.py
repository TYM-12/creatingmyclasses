class Items:
    def __init__(self, name, price):
        self.name = name
        self.price = price
class ShoppingCart:
    def __init__(self):
        self.items = []
        self.total_cost = 0
        # self.items = items
        # self.total_cost = total_cost
    def add_item(self, item):
        self.items.append(item)
        self.total_cost += item.price
        print(f"Total cost is {self.total_cost} and added {item.name} - ${item.price}")
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            self.total_cost -= item.price
        print(f"Total cost is {self.total_cost} and removed {item.name} - ${item.price}")
    def empty_cart(self):
        self.total_cost = 0
        self.items.clear()
    def print_cart_info(self):
        print(f"Total cost is ${self.total_cost}")
        for item in self.items:
            print(f"{item.name} - ${item.price}")

#i see that thanush wanted to have the default values set here. this is fine.
#it can be better if the entire class uses this format instead of declaring for
#each object :)
#then, the shopping cart will look like this:
#TODO: cart = ShoppingCart()
# Shopping_Cart = ShoppingCart()
# item object needs to be created first using Item class before adding it into cart
Shopping_Cart = ShoppingCart(items=[], total_cost=0)
apples = Items(name="apples", price=2.99)
shampoo = Items(name="shampoo", price=3.99)
spectacles = Items(name="spectacles", price=4.99)
# cart.add_item(example_item)
Shopping_Cart.add_item(apples)
Shopping_Cart.add_item(shampoo)
Shopping_Cart.add_item(spectacles)
Shopping_Cart.remove_item(apples)
Shopping_Cart.print_cart_info()
Shopping_Cart.empty_cart()
Shopping_Cart.print_cart_info()