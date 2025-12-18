
class Vehicle:
    def __init__(self, model, brand):
        self.model = model
        self.brand = brand
        self._ligado = False
      
    def __str__(self):
          status = 'ligado' if self._ligado else 'desligado'
          return f' {self.model}   {self.brand}  Status: {status}'
   

    

     

      
      
      