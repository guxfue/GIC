from modelos.cliente import Cliente


class ClientePremium(Cliente):
    #Define clase clientes categoria premium
    
    def __init__(self, nombre, email, telefono, direccion="", nivel_membresia=1):
        
        super().__init__(nombre, email, telefono, direccion)
        self._nivel_membresia = max(1, min(3, nivel_membresia))
    
    @property
    def nivel_membresia(self):
        return self._nivel_membresia
    
    def aumentar_nivel(self):
        #Modifica nivel membresia
        if self._nivel_membresia < 3:
            self._nivel_membresia += 1
    
    def calcular_descuento(self):
        #Descuento segun membresia
        descuentos = {1: 15.0, 2: 20.0, 3: 25.0}
        return descuentos.get(self._nivel_membresia, 15.0)
    
    def obtener_tipo(self):
        return "Premium"
    
    def to_dict(self):
        #Convierte a diccionario segun membresia
        datos = super().to_dict()
        datos['nivel_membresia'] = self._nivel_membresia
        return datos
    
    def __str__(self):
        return f"{super().__str__()} | Nivel: {self._nivel_membresia}"
