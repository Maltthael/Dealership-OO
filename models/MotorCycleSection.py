from models.VehicleSection import Vehicle

class MotorCycle(Vehicle):
    def __init__(self, model, brand, type):
        super().__init__(model, brand)
        self.type = type
       
    def __str__(self):
        return f"{super().__str__()} - Tipo: {self.type}"