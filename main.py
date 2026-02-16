import os
import sys
from servicios.gestor_clientes import GestorClientes
from excepciones.errores import (
    ClienteError,
    EmailInvalidoError,
    TelefonoInvalidoError,
    ClienteNoEncontradoError,
    ClienteDuplicadoError
)


def limpiar_pantalla():
    #Limpia la consola
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    #Pausa la ejecicion hasta que que se presione enter
    input("\nPresione Enter para continuar...")


def mostrar_menu_principal():
    """Muestra el menú principal del sistema."""
    print("\n" + "="*70)
    print(" GESTOR INTELIGENTE DE CLIENTES (GIC)")
    print("="*70)
    print("\n1.  Crear nuevo cliente")
    print("2.  Buscar cliente")
    print("3.  Actualizar cliente")
    print("4.  Eliminar cliente")
    print("5.  Listar todos los clientes")
    print("6.  Listar clientes por tipo")
    print("7.  Ver estadísticas")
    print("8.  Exportar resumen")
    print("9.  Ver logs del sistema")
    print("10. Guardar datos")
    print("0.  Salir")
    print("="*70)


def crear_cliente(gestor):
    #Flujo de creacion nuevo cliente
    limpiar_pantalla()
    print("\n" + "="*70)
    print(" CREAR NUEVO CLIENTE")
    print("="*70)
    
    print("\nTipos de cliente disponibles:")
    print("1. Regular")
    print("2. Premium")
    print("3. Corporativo")
    
    try:
        opcion_tipo = input("\nSeleccione el tipo (1-3): ").strip()
        
        tipos = {'1': 'regular', '2': 'premium', '3': 'corporativo'}
        tipo = tipos.get(opcion_tipo)
        
        if not tipo:
            print("Opción inválida")
            return
        
        # Datos comunes
        print(f"\n--- Datos del cliente {tipo.upper()} ---")
        nombre = input("Nombre completo: ").strip()
        email = input("Email: ").strip()
        telefono = input("Teléfono: ").strip()
        direccion = input("Dirección (opcional): ").strip()
        
        datos = {
            'nombre': nombre,
            'email': email,
            'telefono': telefono,
            'direccion': direccion
        }
        
        # Datos específicos según tipo
        if tipo == 'regular':
            puntos = input("Puntos iniciales (opcional, Enter=0): ").strip()
            datos['puntos'] = int(puntos) if puntos else 0
            
        elif tipo == 'premium':
            nivel = input("Nivel de membresía (1-3, Enter=1): ").strip()
            datos['nivel_membresia'] = int(nivel) if nivel else 1
            
        elif tipo == 'corporativo':
            empresa = input("Nombre de la empresa: ").strip()
            volumen = input("Volumen de compras inicial (opcional, Enter=0): ").strip()
            datos['empresa'] = empresa
            datos['volumen_compras'] = float(volumen) if volumen else 0
        
        # Crea cliente
        cliente = gestor.crear_cliente(tipo, **datos)
        
        print(f"\n Cliente creado exitosamente:")
        print(f"   {cliente}")
        
        # Guarda automáticamente
        gestor.guardar_datos()
        
    except (EmailInvalidoError, TelefonoInvalidoError) as e:
        print(f"\n Error de validación: {e}")
    except ClienteDuplicadoError as e:
        print(f"\n {e}")
    except ValueError as e:
        print(f"\n Valor inválido: {e}")
    except Exception as e:
        print(f"\n Error inesperado: {e}")


def buscar_cliente(gestor):
    #Flujo de busqueda de cliente
    limpiar_pantalla()
    print("\n" + "="*70)
    print(" BUSCAR CLIENTE")
    print("="*70)
    
    print("\n1. Buscar por email")
    print("2. Buscar por nombre")
    
    opcion = input("\nSeleccione una opción (1-2): ").strip()
    
    try:
        if opcion == '1':
            email = input("\nIngrese el email: ").strip()
            cliente = gestor.buscar_por_email(email)
            
            if cliente:
                print("\n Cliente encontrado:")
                print(f"   {cliente}")
                print(f"\n   Registrado: {cliente.fecha_registro}")
            else:
                print("\n Cliente no encontrado")
                
        elif opcion == '2':
            nombre = input("\nIngrese el nombre (búsqueda parcial): ").strip()
            clientes = gestor.buscar_por_nombre(nombre)
            
            if clientes:
                print(f"\n Se encontraron {len(clientes)} cliente(s):")
                for i, cliente in enumerate(clientes, 1):
                    print(f"\n{i}. {cliente}")
            else:
                print("\n No se encontraron clientes")
        else:
            print("\n Opción inválida")
            
    except Exception as e:
        print(f"\n Error: {e}")


def actualizar_cliente(gestor):
    #Flujo que actualiza cliente
    limpiar_pantalla()
    print("\n" + "="*70)
    print(" ACTUALIZAR CLIENTE")
    print("="*70)
    
    try:
        email = input("\nIngrese el email del cliente: ").strip()
        cliente = gestor.obtener_cliente(email)
        
        print(f"\nCliente actual:")
        print(f"   {cliente}")
        
        print("\n¿Qué desea actualizar?")
        print("1. Nombre")
        print("2. Teléfono")
        print("3. Dirección")
        
        # Opciones específicas según tipo
        if cliente.obtener_tipo() == "Regular":
            print("4. Agregar puntos")
        elif cliente.obtener_tipo() == "Premium":
            print("4. Cambiar nivel de membresía")
        elif cliente.obtener_tipo() == "Corporativo":
            print("4. Actualizar empresa")
            print("5. Agregar volumen de compras")
        
        opcion = input("\nSeleccione una opción: ").strip()
        datos = {}
        
        if opcion == '1':
            datos['nombre'] = input("Nuevo nombre: ").strip()
        elif opcion == '2':
            datos['telefono'] = input("Nuevo teléfono: ").strip()
        elif opcion == '3':
            datos['direccion'] = input("Nueva dirección: ").strip()
        elif opcion == '4':
            if cliente.obtener_tipo() == "Regular":
                puntos = int(input("Puntos a agregar: ").strip())
                datos['puntos'] = puntos
            elif cliente.obtener_tipo() == "Premium":
                nivel = int(input("Nuevo nivel (1-3): ").strip())
                datos['nivel_membresia'] = nivel
            elif cliente.obtener_tipo() == "Corporativo":
                datos['empresa'] = input("Nueva empresa: ").strip()
        elif opcion == '5' and cliente.obtener_tipo() == "Corporativo":
            volumen = float(input("Volumen a agregar: ").strip())
            datos['volumen_compras'] = volumen
        else:
            print("\n Opción inválida")
            return
        
        cliente_actualizado = gestor.actualizar_cliente(email, **datos)
        
        print(f"\n Cliente actualizado:")
        print(f"   {cliente_actualizado}")
        
        gestor.guardar_datos()
        
    except ClienteNoEncontradoError as e:
        print(f"\n {e}")
    except (EmailInvalidoError, TelefonoInvalidoError) as e:
        print(f"\n Error de validación: {e}")
    except ValueError as e:
        print(f"\n Valor inválido: {e}")
    except Exception as e:
        print(f"\n Error: {e}")


def eliminar_cliente(gestor):
    #Flujo de eliminacion de cliente
    limpiar_pantalla()
    print("\n" + "="*70)
    print(" ELIMINAR CLIENTE")
    print("="*70)
    
    try:
        email = input("\nIngrese el email del cliente a eliminar: ").strip()
        cliente = gestor.obtener_cliente(email)
        
        print(f"\nCliente a eliminar:")
        print(f"   {cliente}")
        
        confirmacion = input("\n¿Está seguro de eliminar este cliente? (S/N): ").strip().upper()
        
        if confirmacion == 'S':
            gestor.eliminar_cliente(email)
            print("\n Cliente eliminado exitosamente")
            gestor.guardar_datos()
        else:
            print("\n Operación cancelada")
            
    except ClienteNoEncontradoError as e:
        print(f"\n {e}")
    except Exception as e:
        print(f"\n Error: {e}")


def listar_clientes(gestor, filtro_tipo=None):
    #Listar clientes. Filtro por tipo
    limpiar_pantalla()
    titulo = " LISTA DE CLIENTES" if not filtro_tipo else f" CLIENTES {filtro_tipo.upper()}"
    print("\n" + "="*70)
    print(titulo)
    print("="*70)
    
    clientes = gestor.listar_clientes(filtro_tipo=filtro_tipo)
    
    if not clientes:
        print("\n No hay clientes registrados")
        return
    
    print(f"\nTotal: {len(clientes)} cliente(s)\n")
    
    for i, cliente in enumerate(clientes, 1):
        print(f"{i}. {cliente}")
        print(f"   Registrado: {cliente.fecha_registro}\n")


def listar_por_tipo(gestor):
    #Flujo listar clientes por tipo
    print("\nSeleccione el tipo:")
    print("1. Regular")
    print("2. Premium")
    print("3. Corporativo")
    
    opcion = input("\nOpción (1-3): ").strip()
    tipos = {'1': 'regular', '2': 'premium', '3': 'corporativo'}
    
    tipo = tipos.get(opcion)
    if tipo:
        listar_clientes(gestor, filtro_tipo=tipo)
    else:
        print("\n Opción inválida")


def ver_estadisticas(gestor):
    #Mostrar estadisticas del sistema
    limpiar_pantalla()
    print("\n" + "="*70)
    print(" ESTADÍSTICAS DEL SISTEMA")
    print("="*70)
    
    stats = gestor.obtener_estadisticas()
    
    print(f"\n Clientes totales: {stats['total_clientes']}")
    print(f" Clientes activos: {stats['clientes_activos']}")
    print(f" Clientes inactivos: {stats['clientes_inactivos']}")
    
    print("\n Distribución por tipo:")
    for tipo, cantidad in stats['por_tipo'].items():
        print(f"   - {tipo}: {cantidad}")
    
    print(f"\n Descuento promedio: {stats['descuento_promedio']}%")


def ver_logs(gestor):
    #Muestra ultimos logs del sistema
    limpiar_pantalla()
    print("\n" + "="*70)
    print(" LOGS DEL SISTEMA (Últimas 20 operaciones)")
    print("="*70)
    
    try:
        logs = gestor.persistencia.leer_logs(ultimas_lineas=20)
        
        if not logs:
            print("\n No hay logs disponibles")
            return
        
        print()
        for log in logs:
            print(log.strip())
            
    except Exception as e:
        print(f"\n Error al leer logs: {e}")


def main():
    #Funcion principal del sistema
    gestor = GestorClientes()
    
    while True:
        limpiar_pantalla()
        mostrar_menu_principal()
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == '1':
            crear_cliente(gestor)
            pausar()
            
        elif opcion == '2':
            buscar_cliente(gestor)
            pausar()
            
        elif opcion == '3':
            actualizar_cliente(gestor)
            pausar()
            
        elif opcion == '4':
            eliminar_cliente(gestor)
            pausar()
            
        elif opcion == '5':
            listar_clientes(gestor)
            pausar()
            
        elif opcion == '6':
            listar_por_tipo(gestor)
            pausar()
            
        elif opcion == '7':
            ver_estadisticas(gestor)
            pausar()
            
        elif opcion == '8':
            limpiar_pantalla()
            try:
                gestor.exportar_resumen()
            except Exception as e:
                print(f" Error: {e}")
            pausar()
            
        elif opcion == '9':
            ver_logs(gestor)
            pausar()
            
        elif opcion == '10':
            limpiar_pantalla()
            try:
                gestor.guardar_datos()
            except Exception as e:
                print(f" Error: {e}")
            pausar()
            
        elif opcion == '0':
            print("\n¿Desea guardar antes de salir? (S/N): ", end='')
            if input().strip().upper() == 'S':
                gestor.guardar_datos()
            
            print("\n¡Hasta luego! ")
            sys.exit(0)
            
        else:
            print("\n Opción inválida")
            pausar()


if __name__ == "__main__":
    main()