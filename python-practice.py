
class InvlaidOrderError(Exception):
    pass

class Orders:
    def __init__(self, order_id = None, amount = None):
        self.order_id = order_id
        self.amount = amount
    
    def validateOrder(order):

        if not hasattr(order, "order_id"):
            raise InvlaidOrderError("Order ID is missing")
        if not hasattr(order, "amount"):
            raise InvlaidOrderError("Order does not have an amount")
        if order.order_id is None:
            raise InvlaidOrderError("Order ID is None")
        if order.amount is None:
            raise InvlaidOrderError("Order amount is None")
        
    
        return True

order1 = Orders(order_id=1234, amount=250.75)
order2 = Orders()

Orders.validateOrder(order1)
print(order1.amount)
#Orders.validateOrder(order2)

for i in range(5):
    print(i)


a = [1,2,3,4,5]
b = a.copy()

print(type({-1, 0, 1, 2, -1, -4}))

class Person:

    def __init__(self, firstname, lastname, age, gender):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.gender = gender

    def get_fullname(self):
        return f"{self.firstname} {self.lastname}"

def __main__():
    person1 = Person("Jonathan", "Torres", 24 , "Gender")
    print(person1.get_fullname())


if __name__ == "__main__":
    __main__()

