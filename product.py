from payment import payment
from product import product
class order(product, payment):
    def bill(self):
        qty=int(input("Enter the qty: "));
        total=self.price*qty
        self.show_product()
        print("total amount:",total)


obj=order("laptop",1000)
obj.bill()