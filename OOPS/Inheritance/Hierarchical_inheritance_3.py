"""Create a base class Order with attributes like order_id 
customer_name, and amount.Derive two subclasses: 
OnlineOrder (adds payment_mode, delivery_address) 
StoreOrder (adds store_location, pickup_time) 
Implement a method in both subclasses to display order details differently. """
 
class Order: 
    def __init__(self,order_id,customer_name,amount): 
        self.order_id = order_id 
        self.customer_name = customer_name 
        self.amount = amount 
     
    def display(self): 
        print(f"Order Id {self.order_id}\n" 
        f"Customer : {self.customer_name}\n"  
        f"Amount : {self.amount} paid") 
 
class Online_Order(Order): 
    def __init__(self,order_id, customer_name, amount, payment_mode, 
delivery_address): 
        super().__init__(order_id,customer_name,amount) 
        self.payment_mode =  payment_mode 
        self.delivery_address = delivery_address 
         
    def display(self): 
        print("Onilne Order") 
        super().display() 
        print(f" Payment: {self.payment_mode} "  
        f"Address: {self.delivery_address}") 
 
 
class Store_Order(Order): 
    def __init__(self, order_id, customer_name, amount, payment_mode, 
delivery_address, store_location, pickup_time): 
        super().__init__(order_id, customer_name, amount) 
        self.store_location = store_location 
        self.pickup_time = pickup_time 
     
    def display(self): 
        print("\n") 
        super().display() 
        print(f"Store: {self.store_location},\n" 
        f"Pickup: {self.pickup_time}") 
 
o1 = Online_Order(101, "Mukund", 12000, "UPI", "CBE") 
s1 = Store_Order(105, "Rajesh", 12400, "UPI", "Chennai", "T-Nagar", "12:30 PM") 
 
order = [o1,s1] 
 
for o in order: 
    o.display()