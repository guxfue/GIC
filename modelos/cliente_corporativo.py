from modelos.cliente import Cliente


class ClienteCorporativo(Cliente):
    # Define clase tipo corporativo
    
    def __init__(self, nombre, email, telefono, direccion="", 
                empresa="", volumen_compras=0):
        
        super().__init__(nombre, email, telefono, direccion)
        self._empresa = empresa
        self._volumen_compras = volumen_compras
    
    @property
    def empresa(self):
        return self._empresa
    
    @empresa.setter
    def empresa(self, valor):
        self._empresa = valor
    
    @property
    def volumen_compras(self):
        return self._volumen_compras
    
    def actualizar_volumen(self, monto):
        #Actualiza cantidad de compras
        if monto > 0:
            self._volumen_compras += monto
    
    def calcular_descuento(self):
        #Calcula descuento por nivel

        if self._volumen_compras >= 100000:
            return 30.0
        elif self._volumen_compras >= 50000:
            return 25.0
        elif self._volumen_compras >= 10000:
            return 20.0
        return 15.0
    
    def obtener_tipo(self):
        return "Corporativo"
    
    def to_dict(self):
        #Convierte a diccionario
        datos = super().to_dict()
        datos['empresa'] = self._empresa
        datos['volumen_compras'] = self._volumen_compras
        return datos
    
    def __str__(self):
        return (f"{super().__str__()} | Empresa: {self._empresa} | "
                f"Volumen: ${self._volumen_compras:,.2f}")
