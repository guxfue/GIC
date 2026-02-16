# Operaciones CRUD de clientes.

from modelos.cliente import Cliente
from modelos.cliente_regular import ClienteRegular
from modelos.cliente_premium import ClientePremium
from modelos.cliente_corporativo import ClienteCorporativo
from servicios.persistencia import GestorPersistencia
from excepciones.errores import (
    ClienteNoEncontradoError, 
    ClienteDuplicadoError,
    EmailInvalidoError
)


class GestorClientes:
    #Clase para gestionar operaciones con clientes.
        
    def __init__(self):
        #Iniciamos gestor de clientes
        self.clientes = []
        self.persistencia = GestorPersistencia()
        self.cargar_datos()
    
    def crear_cliente(self, tipo, **datos):
        #Creamos cliente segun tipo

        # Verifica si el correo ya existe
        email = datos.get('email')
        if self.buscar_por_email(email):
            raise ClienteDuplicadoError(email)
        
        # Crea cliente según tipo
        tipo = tipo.lower()
        
        if tipo == 'regular':
            cliente = ClienteRegular(
                nombre=datos['nombre'],
                email=datos['email'],
                telefono=datos['telefono'],
                direccion=datos.get('direccion', ''),
                puntos=datos.get('puntos', 0)
            )
        elif tipo == 'premium':
            cliente = ClientePremium(
                nombre=datos['nombre'],
                email=datos['email'],
                telefono=datos['telefono'],
                direccion=datos.get('direccion', ''),
                nivel_membresia=datos.get('nivel_membresia', 1)
            )
        elif tipo == 'corporativo':
            cliente = ClienteCorporativo(
                nombre=datos['nombre'],
                email=datos['email'],
                telefono=datos['telefono'],
                direccion=datos.get('direccion', ''),
                empresa=datos.get('empresa', ''),
                volumen_compras=datos.get('volumen_compras', 0)
            )
        else:
            raise ValueError(f"Tipo de cliente inválido: {tipo}")
        
        self.clientes.append(cliente)
        self.persistencia.registrar_log(
            f"Cliente creado: {cliente.nombre} ({cliente.email}) - Tipo: {tipo}"
        )
        
        return cliente
    
    def buscar_por_email(self, email):
        #Buscar cliente por correo
        for cliente in self.clientes:
            if cliente.email == email:
                return cliente
        return None
    
    def buscar_por_nombre(self, nombre):
        #Busca cliente por nombre(parcial)
        nombre_lower = nombre.lower()
        return [c for c in self.clientes if nombre_lower in c.nombre.lower()]
    
    def obtener_cliente(self, email):
        #Obtiene cliente por correo. Lanza excepcion si no se encuentra
        cliente = self.buscar_por_email(email)
        if not cliente:
            raise ClienteNoEncontradoError(email)
        return cliente
    
    def actualizar_cliente(self, email, **datos):
        #Actualiza datos de cliente
        cliente = self.obtener_cliente(email)
        
        # Actualiza campos permitidos
        if 'nombre' in datos:
            cliente.nombre = datos['nombre']
        if 'telefono' in datos:
            cliente.telefono = datos['telefono']
        if 'direccion' in datos:
            cliente.direccion = datos['direccion']
        
        # Actualiza campos específicos según tipo
        if isinstance(cliente, ClienteRegular) and 'puntos' in datos:
            cliente.agregar_puntos(datos['puntos'])
        elif isinstance(cliente, ClientePremium) and 'nivel_membresia' in datos:
            cliente._nivel_membresia = datos['nivel_membresia']
        elif isinstance(cliente, ClienteCorporativo):
            if 'empresa' in datos:
                cliente.empresa = datos['empresa']
            if 'volumen_compras' in datos:
                cliente.actualizar_volumen(datos['volumen_compras'])
        
        self.persistencia.registrar_log(
            f"Cliente actualizado: {cliente.nombre} ({email})"
        )
        
        return cliente
    
    def eliminar_cliente(self, email):
        #Borramos cliente de sistema
        cliente = self.obtener_cliente(email)
        self.clientes.remove(cliente)
        
        self.persistencia.registrar_log(
            f"Cliente eliminado: {cliente.nombre} ({email})"
        )
        
        return True
    
    def listar_clientes(self, filtro_tipo=None, solo_activos=True):
        #Lista todos los clientes. Con filtro
        resultado = self.clientes.copy()
        
        if solo_activos:
            resultado = [c for c in resultado if c.activo]
        
        if filtro_tipo:
            filtro_tipo = filtro_tipo.lower()
            resultado = [c for c in resultado if c.obtener_tipo().lower() == filtro_tipo]
        
        return resultado
    
    def obtener_estadisticas(self):
        #Genera estadisticas del sistema
        total = len(self.clientes)
        activos = len([c for c in self.clientes if c.activo])
        
        por_tipo = {}
        for cliente in self.clientes:
            tipo = cliente.obtener_tipo()
            por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
        
        descuento_promedio = sum(c.calcular_descuento() for c in self.clientes) / total if total > 0 else 0
        
        return {
            'total_clientes': total,
            'clientes_activos': activos,
            'clientes_inactivos': total - activos,
            'por_tipo': por_tipo,
            'descuento_promedio': round(descuento_promedio, 2)
        }
    
    def guardar_datos(self):
        #Guardado manual de datos en JSON y CSV
        try:
            self.persistencia.guardar_json(self.clientes)
            self.persistencia.guardar_csv(self.clientes)
            print(" Datos guardados correctamente")
        except Exception as e:
            print(f" Error al guardar datos: {e}")
    
    def cargar_datos(self):
        #Carga clientes desde JSON
        try:
            datos = self.persistencia.cargar_json()
            
            for dato in datos:
                tipo = dato.get('tipo', 'regular').lower()
                
                try:
                    if tipo == 'regular':
                        cliente = ClienteRegular(
                            nombre=dato['nombre'],
                            email=dato['email'],
                            telefono=dato['telefono'],
                            direccion=dato.get('direccion', ''),
                            puntos=dato.get('puntos', 0)
                        )
                    elif tipo == 'premium':
                        cliente = ClientePremium(
                            nombre=dato['nombre'],
                            email=dato['email'],
                            telefono=dato['telefono'],
                            direccion=dato.get('direccion', ''),
                            nivel_membresia=dato.get('nivel_membresia', 1)
                        )
                    elif tipo == 'corporativo':
                        cliente = ClienteCorporativo(
                            nombre=dato['nombre'],
                            email=dato['email'],
                            telefono=dato['telefono'],
                            direccion=dato.get('direccion', ''),
                            empresa=dato.get('empresa', ''),
                            volumen_compras=dato.get('volumen_compras', 0)
                        )
                    else:
                        continue
                    
                    # Restaura estado
                    if not dato.get('activo', True):
                        cliente.desactivar()
                    
                    self.clientes.append(cliente)
                    
                except Exception as e:
                    print(f"Error al cargar cliente {dato.get('email')}: {e}")
                    continue
            
            print(f" Cargados {len(self.clientes)} clientes")
            
        except Exception as e:
            print(f" Error al cargar datos: {e}")
    
    def exportar_resumen(self):
        #Exporta resumen de clientes
        self.persistencia.exportar_resumen(self.clientes)
        print(" Resumen exportado correctamente")