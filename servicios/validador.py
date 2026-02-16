import re
from excepciones.errores import EmailInvalidoError, TelefonoInvalidoError


class Validador:
    #Validador de datos de clientes
    
    @staticmethod
    def validar_email(email):
        #Validar formato correo
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(patron, email):
            raise EmailInvalidoError(email)
        
        return True
    
    @staticmethod
    def validar_telefono(telefono):
        #Valida formato telefono, eliminando espacios, guiones y paréntesis
        telefono_limpio = re.sub(r'[\s\-\(\)]', '', telefono)
        
        # Valida que contenga solo números y tenga longitud adecuada
        if not re.match(r'^\+?\d{8,15}$', telefono_limpio):
            raise TelefonoInvalidoError(telefono)
        
        return True
    
    @staticmethod
    def validar_nombre(nombre):
        #Valida que nombre no este vacio
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        
        return True
