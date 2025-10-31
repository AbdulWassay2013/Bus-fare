class vehicle:
    def __init__(self,place):
        self.place = place
class bus(vehicle):
    def __init__(self,place,bus_fare):
        self.bus_fare = bus_fare
        vehicle.__init__(self,place)
obj = bus("Sahiwal",200)
print("You Are Going To", obj.place,"And You Fare is", obj.bus_fare)
    