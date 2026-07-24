#METHOD OVERRIDING
class meth:
    def add(self,a=0,b=0,c=0):
        return a+b+c
    
obj=meth()
print(obj.add(10,50))
print(obj.add(10,50,100))




#METHOD OVERLODING
class payment:
    def pay(self):
        pass
    print ("payment proccess started....")

class upi(payment):
    def pay(self):
        return "Payment done using UPI"
    
class gpay(payment):
    def pay(self):
        return "Payment done using GPay"

class payment_module:
    def payment_proccess(self,obj):
        print(obj.pay())

p=payment_module()
print ("payment")
print("!.upi\n2.gpay\n3.card\n4.exit")
choice=int(input("enter your choice:"))
match choice:
    case 1:
        obj=upi()
        #print(u.pay())
    case 2:
        obj=gpay()
        #print(g.pay())  

    case 3:
        pass
    case 4:
        exit()
    case _:
        print("invalid")

p.payment_proccess(obj) 

#multiple obj
obj=[upi(),gpay()]
for i in obj:
    print(i.pay())