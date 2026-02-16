from datetime import datetime
from servicios.validador import Validador


class Cliente:
    #Clase base cliente
    
    def __init__(self, nombre, email, telefono, direccion=""):
        
        # Validaciones
        Validador.validar_nombre(nombre)
        Validador.validar_email(email)
        Validador.validar_telefono(telefono)
        
        self._nombre = nombre
        self._email = email
        self._telefono = telefono
        self._direccion = direccion
        self._fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._activo = True
    
    # Getters y Setters
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor):
        Validador.validar_nombre(valor)
        self._nombre = valor
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, valor):
        Validador.validar_email(valor)
        self._email = valor
    
    @property
    def telefono(self):
        return self._telefono
    
    @telefono.setter
    def telefono(self, valor):
        Validador.validar_telefono(valor)
        self._telefono = valor
    
    @property
    def direccion(self):
        return self._direccion
    
    @direccion.setter
    def direccion(self, valor):
        self._direccion = valor
    
    @property
    def fecha_registro(self):
        return self._fecha_registro
    
    @property
    def activo(self):
        return self._activo
    
    def activar(self):
        #Para activar y desactivar clientes
        self._activo = True
    
    def desactivar(self):
        self._activo = False
    
    def calcular_descuento(self):
        #Calcular descuento a clientes. Se sobrescribe para cada categoria de cliente
        return 0.0
    
    def obtener_tipo(self):
        #Decuelve el tipo de cliente
        return "Regular"
    
    def to_dict(self):
        #Convierte clientes en diccionarios para poder guardar informacion
        
        return {
            'nombre': self._nombre,
            'email': self._email,
            'telefono': self._telefono,
            'direccion': self._direccion,
            'fecha_registro': self._fecha_registro,
            'activo': self._activo,
            'tipo': self.obtener_tipo(),
            'descuento': self.calcular_descuento()
        }
    
    def __str__(self):
        #Muestra al cliente como texto
        estado = "Activo" if self._activo else "Inactivo"
        return (f"{self.obtener_tipo()} - {self._nombre} | "
                f"Email: {self._email} | Tel: {self._telefono} | "
                f"Estado: {estado} | Descuento: {self.calcular_descuento()}%")
    
    def __eq__(self, otro):
        #compara clientes por correo
        if not isinstance(otro, Cliente):
            return False
        return self._email == otro._email
    
    def __repr__(self):
        #Representación técnica del cliente
        return f"{self.__class__.__name__}(nombre='{self._nombre}', email='{self._email}')"
