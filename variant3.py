

class CargoTrain:
    def __init__(self,train_id, cars=None):
        self.train_id = train_id
        if cars is None:
            self.cars = []
        else:
            self.cars = cars

    def add_car(self, weight):
        self.cars.append(weight)

    def __len__(self):
        return len(self.cars)
    
    def __str__(self):
        return f"Train {self.train_id} with {len(self.cars)} cars"
    
    def __repr__(self):
        return f"CargoTrain('{self.train_id}')"
    
    def __add__(self, other):
        if isinstance(other,CargoTrain):
            new_cargo = f"{self.train_id}-{other.train_id}"
            new_cars = self.cars + other.cars
            return CargoTrain(new_cargo,new_cars)
        return NotImplemented
    
    def __eq__(self, other):
        if isinstance(other.cars,CargoTrain):
            if other.cars == self.cars:
                return True
        return NotImplemented
    
    def __bool__(self):
        return True if len(self.cars) > 0 else False
    
t1 = CargoTrain("Express")
t1.add_car(50)
t1.add_car(40)

t2 = CargoTrain("Local")
t2.add_car(30)

t4 = CargoTrain("Empty")

print(str(t1))
print(repr(t1))
print(len(t1))

t3 = t1 + t2
print(str(t3))
print(t3.cars)

print(t1 == t2)
print(bool(t1))
print(bool(t4))