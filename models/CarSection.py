from models.VehicleSection import Vehicle

class Cars(Vehicle):
    def __init__(self, model, brand, doors):
        super().__init__(model, brand)
        self.doors = doors
        
    def __str__(self):
        return f"{super().__str__()} - Portas: {self.doors}"