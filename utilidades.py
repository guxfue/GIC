"""
Utilidades adicionales para el sistema GIC.
"""

import os
import json
from datetime import datetime


def verificar_estructura():
    """Verifica y crea la estructura de directorios necesaria."""
    directorios = ['datos', 'tests']
    
    for directorio in directorios:
        if not os.path.exists(directorio):
            os.makedirs(directorio)
            print(f" Directorio '{directorio}/' creado")
        else:
            print(f" Directorio '{directorio}/' existe")


def limpiar_datos():
    """Limpia todos los archivos de datos."""
    print("\n  ADVERTENCIA: Esta acción eliminará todos los datos")
    confirmacion = input("¿Está seguro? Escriba 'CONFIRMAR' para continuar: ").strip()
    
    if confirmacion != 'CONFIRMAR':
        print(" Operación cancelada")
        return
    
    archivos = [
        'datos/clientes.json',
        'datos/clientes.csv',
        'datos/logs.txt'
    ]
    
    for archivo in archivos:
        try:
            if os.path.exists(archivo):
                os.remove(archivo)
                print(f" {archivo} eliminado")
        except Exception as e:
            print(f" Error al eliminar {archivo}: {e}")
    
    print("\n Limpieza completada")


def analizar_datos():
    """Analiza los datos almacenados en JSON."""
    ruta_json = 'datos/clientes.json'
    
    if not os.path.exists(ruta_json):
        print(" No hay datos para analizar")
        return
    
    try:
        with open(ruta_json, 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
        
        print("\n" + "="*70)
        print(" ANÁLISIS DE DATOS")
        print("="*70)
        
        print(f"\n Total de registros: {len(datos)}")
        
        # Análisis por tipo
        tipos = {}
        for cliente in datos:
            tipo = cliente.get('tipo', 'Desconocido')
            tipos[tipo] = tipos.get(tipo, 0) + 1
        
        print("\n Distribución por tipo:")
        for tipo, cantidad in sorted(tipos.items()):
            porcentaje = (cantidad / len(datos) * 100) if datos else 0
            print(f"   {tipo}: {cantidad} ({porcentaje:.1f}%)")
        
        # Análisis de descuentos
        descuentos = [c.get('descuento', 0) for c in datos]
        if descuentos:
            print(f"\n Descuentos:")
            print(f"   - Mínimo: {min(descuentos)}%")
            print(f"   - Máximo: {max(descuentos)}%")
            print(f"   - Promedio: {sum(descuentos)/len(descuentos):.2f}%")
        
        # Análisis de actividad
        activos = len([c for c in datos if c.get('activo', True)])
        print(f"\n Clientes activos: {activos}")
        print(f" Clientes inactivos: {len(datos) - activos}")
        
        # Tamaño del archivo
        tamaño = os.path.getsize(ruta_json)
        print(f"\n Tamaño del archivo: {tamaño} bytes ({tamaño/1024:.2f} KB)")
        
    except Exception as e:
        print(f"\n Error al analizar datos: {e}")


def menu_utilidades():
    """Menú de utilidades del sistema."""
    while True:
        print("\n" + "="*70)
        print(" UTILIDADES DEL SISTEMA GIC")
        print("="*70)
        print("\n1. Verificar estructura de directorios")
        print("2. Crear datos de prueba")
        print("3. Analizar datos existentes")
        print("4. Limpiar todos los datos")
        print("5. Ver información del sistema")
        print("0. Volver")
        print("="*70)
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == '1':
            verificar_estructura()
            input("\nPresione Enter para continuar...")
            
        elif opcion == '2':
            os.system('python crear_datos_prueba.py')
            input("\nPresione Enter para continuar...")
            
        elif opcion == '3':
            analizar_datos()
            input("\nPresione Enter para continuar...")
            
        elif opcion == '4':
            limpiar_datos()
            input("\nPresione Enter para continuar...")
            
        elif opcion == '5':
            print(f"\n Sistema: Gestor Inteligente de Clientes v1.0")
            print(f" Python: {sys.version}")
            print(f" Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            input("\nPresione Enter para continuar...")
            
        elif opcion == '0':
            break
        else:
            print("\n Opción inválida")
            input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    import sys
    menu_utilidades()
