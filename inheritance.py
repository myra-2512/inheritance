class Vehicle:

    def __init__(self,name,mileage,max_speed):
        self.name=name
        self.mileage=mileage
        self.max_speed=max_speed

class Bus(Vehicle):
    pass

school_bus=Bus("School Volvo",180,100)
print("Vehicle Name:",school_bus.name,",Mileage:",school_bus.mileage,",Max_speed:",school_bus.max_speed)

print(issubclass(Bus,Vehicle))