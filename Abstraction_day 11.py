from abc import ABC,abstractmethod
class delivery(ABC):
    @abstractmethod
    def deliver(self,order_id):
        pass
    def order_status(self):
        print("Order is being processed")
class BikeDelivery(delivery):
    def deliver(self,order_id):
        print("Order",order_id,"delivered by Bike")
class CarDelivery(delivery):
    def deliver(self,order_id):
        print("Order",order_id,"delivered by Car")
class DroneDelivery(delivery):
    def deliver(self,order_id):
        print("Order",order_id,"delivered by Drone")
d1=BikeDelivery()
d2=CarDelivery()
d3=DroneDelivery()
d1.deliver(101)
d2.deliver(102)
d3.deliver(103)
