import json
import csv
import os
from datetime import datetime
from excepciones.errores import ArchivoError


class GestorPersistencia:
    #Clase para persistencia de datos
    
    def __init__(self, ruta_base="datos"):
        self.ruta_base = ruta_base
        self.archivo_json = os.path.join(ruta_base, "clientes.json")
        self.archivo_csv = os.path.join(ruta_base, "clientes.csv")
        self.archivo_logs = os.path.join(ruta_base, "logs.txt")
        
        # Crea directorio si no existe
        if not os.path.exists(ruta_base):
            os.makedirs(ruta_base)
    
    def guardar_json(self, clientes):
        #Guardamos lista de clientes en JSON
        try:
            datos = [cliente.to_dict() for cliente in clientes]
            
            with open(self.archivo_json, 'w', encoding='utf-8') as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
            
            self.registrar_log(f"Guardados {len(clientes)} clientes en JSON")
            
        except Exception as e:
            raise ArchivoError(f"Error al guardar JSON: {e}")
    
    def cargar_json(self):
        #Cargas clientes desde JSON
        try:
            if not os.path.exists(self.archivo_json):
                return []
            
            with open(self.archivo_json, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
            
            self.registrar_log(f"Cargados {len(datos)} clientes desde JSON")
            return datos
            
        except json.JSONDecodeError as e:
            raise ArchivoError(f"Error al leer JSON: {e}")
        except Exception as e:
            raise ArchivoError(f"Error al cargar JSON: {e}")
    
    def guardar_csv(self, clientes):
        #Guardar clientes en CSV
        try:
            if not clientes:
                return
            
            # Obtiene todas las claves de los diccionarios
            datos = [cliente.to_dict() for cliente in clientes]
            campos = list(datos[0].keys())
            
            with open(self.archivo_csv, 'w', newline='', encoding='utf-8') as archivo:
                writer = csv.DictWriter(archivo, fieldnames=campos)
                writer.writeheader()
                writer.writerows(datos)
            
            self.registrar_log(f"Guardados {len(clientes)} clientes en CSV")
            
        except Exception as e:
            raise ArchivoError(f"Error al guardar CSV: {e}")
    
    def cargar_csv(self):
        #Carga list desde CSV
        try:
            if not os.path.exists(self.archivo_csv):
                return []
            
            with open(self.archivo_csv, 'r', encoding='utf-8') as archivo:
                reader = csv.DictReader(archivo)
                datos = list(reader)
            
            self.registrar_log(f"Cargados {len(datos)} clientes desde CSV")
            return datos
            
        except Exception as e:
            raise ArchivoError(f"Error al cargar CSV: {e}")
    
    def registrar_log(self, mensaje):
        #Registra operacion en archivo log
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] {mensaje}\n"
            
            with open(self.archivo_logs, 'a', encoding='utf-8') as archivo:
                archivo.write(log_entry)
                
        except Exception as e:
            print(f"Error al escribir log: {e}")
    
    def leer_logs(self, ultimas_lineas=50):
        #Lee las ultimas líneas del log
        try:
            if not os.path.exists(self.archivo_logs):
                return []
            
            with open(self.archivo_logs, 'r', encoding='utf-8') as archivo:
                lineas = archivo.readlines()
            
            return lineas[-ultimas_lineas:]
            
        except Exception as e:
            raise ArchivoError(f"Error al leer logs: {e}")
    
    def exportar_resumen(self, clientes, nombre_archivo="resumen.txt"):
        #Exporta resumen de clientes a txt.
        try:
            ruta = os.path.join(self.ruta_base, nombre_archivo)
            
            with open(ruta, 'w', encoding='utf-8') as archivo:
                archivo.write("="*70 + "\n")
                archivo.write("RESUMEN DE CLIENTES - GIC\n")
                archivo.write(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                archivo.write("="*70 + "\n\n")
                
                # Estadísticas generales
                archivo.write(f"Total de clientes: {len(clientes)}\n")
                
                tipos = {}
                for cliente in clientes:
                    tipo = cliente.obtener_tipo()
                    tipos[tipo] = tipos.get(tipo, 0) + 1
                
                archivo.write("\nClientes por tipo:\n")
                for tipo, cantidad in tipos.items():
                    archivo.write(f"  - {tipo}: {cantidad}\n")
                
                # Detalle de clientes
                archivo.write("\n" + "="*70 + "\n")
                archivo.write("DETALLE DE CLIENTES\n")
                archivo.write("="*70 + "\n\n")
                
                for i, cliente in enumerate(clientes, 1):
                    archivo.write(f"{i}. {cliente}\n")
                    archivo.write(f"   Registrado: {cliente.fecha_registro}\n\n")
            
            self.registrar_log(f"Exportado resumen a {nombre_archivo}")
            
        except Exception as e:
            raise ArchivoError(f"Error al exportar resumen: {e}")
