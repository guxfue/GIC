# Excepciones personalizadas

from .errores import (
    ClienteError,
    EmailInvalidoError,
    TelefonoInvalidoError,
    ClienteNoEncontradoError,
    ClienteDuplicadoError,
    ArchivoError
)

__all__ = [
    'ClienteError',
    'EmailInvalidoError',
    'TelefonoInvalidoError',
    'ClienteNoEncontradoError',
    'ClienteDuplicadoError',
    'ArchivoError'
]
