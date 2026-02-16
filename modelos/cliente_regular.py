from modelos.cliente import Cliente


class ClienteRegular(Cliente):
    #Define clase cliente categoria regular
    
    def __init__(self, nombre, email, telefono, direccion="", puntos=0):
        
        super().__init__(nombre, email, telefono, direccion)
        self._puntos = puntos
    
    @property
    def puntos(self):
        return self._puntos
    
    def agregar_puntos(self, cantidad):
        #Agrega puntos al cliente
        if cantidad > 0:
            self._puntos += cantidad
    
    def canjear_puntos(self, cantidad):
        #Para canjear puntos acumulados
        if 0 < cantidad <= self._puntos:
            self._puntos -= cantidad
            return True
        return False
    
    def calcular_descuento(self):
        #Calcula descuento en base a puntaje

        if self._puntos >= 1000:
            return 10.0
        elif self._puntos >= 500:
            return 5.0
        return 0.0
    
    def obtener_tipo(self):
        return "Regular"
    
    def to_dict(self):
        #Convierte a diccionario
        datos = super().to_dict()
        datos['puntos'] = self._puntos
        return datos
    
    def __str__(self):
        return f"{super().__str__()} | Puntos: {self._puntos}"
