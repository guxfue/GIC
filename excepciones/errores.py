# Excepciones personalizadas

class ClienteError(Exception):
    """Excepción base para errores relacionados con clientes."""
    pass


class EmailInvalidoError(ClienteError):
    # Excepciones para correos con mal formato
    def __init__(self, email):
        self.email = email
        super().__init__(f"Email inválido: {email}")


class TelefonoInvalidoError(ClienteError):
    # Excepciones para telefonos con mal formato
    def __init__(self, telefono):
        self.telefono = telefono
        super().__init__(f"Teléfono inválido: {telefono}")


class ClienteNoEncontradoError(ClienteError):
    # Excepciones para clientes inexistentes
    def __init__(self, identificador):
        self.identificador = identificador
        super().__init__(f"Cliente no encontrado: {identificador}")


class ClienteDuplicadoError(ClienteError):
    # Excepciones para clientes existentes
    def __init__(self, email):
        self.email = email
        super().__init__(f"Cliente con email {email} ya existe")


class ArchivoError(Exception):
    # Excepciones para errores de archivo
    pass
