import unittest
import os
import shutil
from modelos.cliente_regular import ClienteRegular
from modelos.cliente_premium import ClientePremium
from modelos.cliente_corporativo import ClienteCorporativo
from servicios.gestor_clientes import GestorClientes
from servicios.validador import Validador
from excepciones.errores import (
    EmailInvalidoError,
    TelefonoInvalidoError,
    ClienteNoEncontradoError,
    ClienteDuplicadoError
)


class TestValidador(unittest.TestCase):
    #Pruebas del validador de datos
    
    def test_email_valido(self):
        #Prueba de validacion de correos formato correcto.
        emails_validos = [
            "test@example.com",
            "user.name@domain.co",
            "user+tag@example.org"
        ]
        for email in emails_validos:
            self.assertTrue(Validador.validar_email(email))
    
    def test_email_invalido(self):
        #Prueba de validacion de correos formato invalido.
        emails_invalidos = [
            "test@",
            "@example.com",
            "test.example.com",
            "test @example.com"
        ]
        for email in emails_invalidos:
            with self.assertRaises(EmailInvalidoError):
                Validador.validar_email(email)
    
    def test_telefono_valido(self):
        #Prueba de validacion de telefonos formato correcto.
        telefonos_validos = [
            "+56912345678",
            "912345678",
            "+1-555-123-4567",
            "(555) 123-4567"
        ]
        for telefono in telefonos_validos:
            self.assertTrue(Validador.validar_telefono(telefono))
    
    def test_telefono_invalido(self):
        #Prueba de validacion de telefonos formato invalido.
        telefonos_invalidos = [
            "123",
            "abcd1234",
            "123-abc-5678"
        ]
        for telefono in telefonos_invalidos:
            with self.assertRaises(TelefonoInvalidoError):
                Validador.validar_telefono(telefono)
    
    def test_nombre_vacio(self):
        #Prueba validación de nombre vacío
        with self.assertRaises(ValueError):
            Validador.validar_nombre("")
        with self.assertRaises(ValueError):
            Validador.validar_nombre("   ")


class TestClienteRegular(unittest.TestCase):
    #Pruebas para ClienteRegular
    
    def setUp(self):
        #Configura antes de cada prueba
        self.cliente = ClienteRegular(
            nombre="Juan Pérez",
            email="juan@example.com",
            telefono="+56912345678",
            direccion="Calle Falsa 123",
            puntos=100
        )
    
    def test_creacion_cliente(self):
        #Prueba la creación de un cliente regular
        self.assertEqual(self.cliente.nombre, "Juan Pérez")
        self.assertEqual(self.cliente.email, "juan@example.com")
        self.assertEqual(self.cliente.puntos, 100)
        self.assertTrue(self.cliente.activo)
    
    def test_agregar_puntos(self):
        #Prueba agregar puntos al cliente
        self.cliente.agregar_puntos(50)
        self.assertEqual(self.cliente.puntos, 150)
    
    def test_canjear_puntos(self):
        #Prueba canjear puntos del cliente
        resultado = self.cliente.canjear_puntos(50)
        self.assertTrue(resultado)
        self.assertEqual(self.cliente.puntos, 50)
    
    def test_canjear_puntos_insuficientes(self):
        #Prueba canjear más puntos de los disponibles
        resultado = self.cliente.canjear_puntos(200)
        self.assertFalse(resultado)
        self.assertEqual(self.cliente.puntos, 100)
    
    def test_calcular_descuento(self):
        #Prueba el cálculo de descuento según puntos
        self.assertEqual(self.cliente.calcular_descuento(), 0.0)
        
        self.cliente.agregar_puntos(400)  # Total: 500
        self.assertEqual(self.cliente.calcular_descuento(), 5.0)
        
        self.cliente.agregar_puntos(500)  # Total: 1000
        self.assertEqual(self.cliente.calcular_descuento(), 10.0)
    
    def test_obtener_tipo(self):
        #Prueba obtener el tipo de cliente
        self.assertEqual(self.cliente.obtener_tipo(), "Regular")
    
    def test_to_dict(self):
        #Prueba la conversión a diccionario
        datos = self.cliente.to_dict()
        self.assertEqual(datos['nombre'], "Juan Pérez")
        self.assertEqual(datos['email'], "juan@example.com")
        self.assertEqual(datos['tipo'], "Regular")
        self.assertEqual(datos['puntos'], 100)


class TestClientePremium(unittest.TestCase):
    #Pruebas para ClientePremium
    
    def setUp(self):
        #Configura antes de cada prueba
        self.cliente = ClientePremium(
            nombre="María González",
            email="maria@example.com",
            telefono="+56987654321",
            direccion="Av. Principal 456",
            nivel_membresia=2
        )
    
    def test_creacion_cliente(self):
        #Prueba la creación de un cliente premium
        self.assertEqual(self.cliente.nombre, "María González")
        self.assertEqual(self.cliente.nivel_membresia, 2)
    
    def test_calcular_descuento(self):
        #Prueba el cálculo de descuento según nivel
        descuentos_esperados = {1: 15.0, 2: 20.0, 3: 25.0}
        
        for nivel, descuento in descuentos_esperados.items():
            cliente = ClientePremium(
                nombre="Test",
                email=f"test{nivel}@example.com",
                telefono="+56900000000",
                nivel_membresia=nivel
            )
            self.assertEqual(cliente.calcular_descuento(), descuento)
    
    def test_aumentar_nivel(self):
        #Prueba aumentar el nivel de membresía
        self.cliente.aumentar_nivel()
        self.assertEqual(self.cliente.nivel_membresia, 3)
        
        # No debe superar nivel 3
        self.cliente.aumentar_nivel()
        self.assertEqual(self.cliente.nivel_membresia, 3)
    
    def test_obtener_tipo(self):
        #Prueba obtener el tipo de cliente
        self.assertEqual(self.cliente.obtener_tipo(), "Premium")


class TestClienteCorporativo(unittest.TestCase):
    #Pruebas para ClienteCorporativo
    
    def setUp(self):
        #Configura antes de cada prueba
        self.cliente = ClienteCorporativo(
            nombre="Carlos Empresario",
            email="carlos@empresa.com",
            telefono="+56955555555",
            direccion="Corporativo 789",
            empresa="TechCorp SA",
            volumen_compras=25000
        )
    
    def test_creacion_cliente(self):
        #Prueba la creación de un cliente corporativo
        self.assertEqual(self.cliente.nombre, "Carlos Empresario")
        self.assertEqual(self.cliente.empresa, "TechCorp SA")
        self.assertEqual(self.cliente.volumen_compras, 25000)
    
    def test_actualizar_volumen(self):
        #Prueba actualizar el volumen de compras
        self.cliente.actualizar_volumen(5000)
        self.assertEqual(self.cliente.volumen_compras, 30000)
    
    def test_calcular_descuento(self):
        #Prueba el cálculo de descuento según volumen
        # Volumen: 25000 -> Descuento: 25%
        self.assertEqual(self.cliente.calcular_descuento(), 25.0)
        
        # Volumen: 5000 -> Descuento: 15%
        cliente2 = ClienteCorporativo(
            nombre="Test",
            email="test@empresa.com",
            telefono="+56900000000",
            empresa="Test Inc",
            volumen_compras=5000
        )
        self.assertEqual(cliente2.calcular_descuento(), 15.0)
    
    def test_obtener_tipo(self):
        #Prueba obtener el tipo de cliente.
        self.assertEqual(self.cliente.obtener_tipo(), "Corporativo")


class TestGestorClientes(unittest.TestCase):
    #Pruebas para el GestorClientes
    
    def setUp(self):
        #Configura antes de cada prueba
        # Usar directorio temporal para pruebas
        self.ruta_pruebas = "datos_test"
        if os.path.exists(self.ruta_pruebas):
            shutil.rmtree(self.ruta_pruebas)
        os.makedirs(self.ruta_pruebas)
        
        self.gestor = GestorClientes()
        self.gestor.persistencia.ruta_base = self.ruta_pruebas
        self.gestor.persistencia.archivo_json = os.path.join(self.ruta_pruebas, "clientes.json")
        self.gestor.persistencia.archivo_csv = os.path.join(self.ruta_pruebas, "clientes.csv")
        self.gestor.persistencia.archivo_logs = os.path.join(self.ruta_pruebas, "logs.txt")
        self.gestor.clientes = []
    
    def tearDown(self):
        #Limpia después de cada prueba.
        if os.path.exists(self.ruta_pruebas):
            shutil.rmtree(self.ruta_pruebas)
    
    def test_crear_cliente_regular(self):
        #Prueba crear un cliente regular.
        cliente = self.gestor.crear_cliente(
            'regular',
            nombre="Test User",
            email="test@example.com",
            telefono="+56912345678",
            puntos=50
        )
        
        self.assertEqual(len(self.gestor.clientes), 1)
        self.assertIsInstance(cliente, ClienteRegular)
        self.assertEqual(cliente.puntos, 50)
    
    def test_crear_cliente_duplicado(self):
        #Prueba crear un cliente con email duplicado
        self.gestor.crear_cliente(
            'regular',
            nombre="User 1",
            email="duplicate@example.com",
            telefono="+56912345678"
        )
        
        with self.assertRaises(ClienteDuplicadoError):
            self.gestor.crear_cliente(
                'premium',
                nombre="User 2",
                email="duplicate@example.com",
                telefono="+56987654321"
            )
    
    def test_buscar_por_email(self):
        #Prueba buscar cliente por email.
        self.gestor.crear_cliente(
            'regular',
            nombre="Search Test",
            email="search@example.com",
            telefono="+56912345678"
        )
        
        cliente = self.gestor.buscar_por_email("search@example.com")
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente.nombre, "Search Test")
        
        cliente_inexistente = self.gestor.buscar_por_email("noexiste@example.com")
        self.assertIsNone(cliente_inexistente)
    
    def test_actualizar_cliente(self):
        #Prueba actualizar datos de cliente
        self.gestor.crear_cliente(
            'regular',
            nombre="Original",
            email="update@example.com",
            telefono="+56912345678"
        )
        
        cliente = self.gestor.actualizar_cliente(
            "update@example.com",
            nombre="Actualizado",
            telefono="+56987654321"
        )
        
        self.assertEqual(cliente.nombre, "Actualizado")
        self.assertEqual(cliente.telefono, "+56987654321")
    
    def test_eliminar_cliente(self):
        #Prueba eliminar un cliente
        self.gestor.crear_cliente(
            'regular',
            nombre="Delete Test",
            email="delete@example.com",
            telefono="+56912345678"
        )
        
        self.assertEqual(len(self.gestor.clientes), 1)
        
        self.gestor.eliminar_cliente("delete@example.com")
        self.assertEqual(len(self.gestor.clientes), 0)
    
    def test_eliminar_cliente_inexistente(self):
        #Prueba eliminar un cliente inexistente
        with self.assertRaises(ClienteNoEncontradoError):
            self.gestor.eliminar_cliente("noexiste@example.com")
    
    def test_listar_clientes_por_tipo(self):
        #Prueba listar clientes filtrados por tipo
        self.gestor.crear_cliente('regular', nombre="R1", email="r1@example.com", telefono="+56911111111")
        self.gestor.crear_cliente('premium', nombre="P1", email="p1@example.com", telefono="+56922222222")
        self.gestor.crear_cliente('corporativo', nombre="C1", email="c1@example.com", telefono="+56933333333")
        self.gestor.crear_cliente('regular', nombre="R2", email="r2@example.com", telefono="+56944444444")
        
        regulares = self.gestor.listar_clientes(filtro_tipo='regular')
        self.assertEqual(len(regulares), 2)
        
        premium = self.gestor.listar_clientes(filtro_tipo='premium')
        self.assertEqual(len(premium), 1)
    
    def test_obtener_estadisticas(self):
        #Prueba obtener estadísticas del sistema
        self.gestor.crear_cliente('regular', nombre="R1", email="r1@example.com", telefono="+56911111111")
        self.gestor.crear_cliente('premium', nombre="P1", email="p1@example.com", telefono="+56922222222")
        
        stats = self.gestor.obtener_estadisticas()
        
        self.assertEqual(stats['total_clientes'], 2)
        self.assertEqual(stats['clientes_activos'], 2)
        self.assertEqual(stats['por_tipo']['Regular'], 1)
        self.assertEqual(stats['por_tipo']['Premium'], 1)
    
    def test_guardar_y_cargar_datos(self):
        #Prueba guardar y cargar datos
        # Crear clientes
        self.gestor.crear_cliente('regular', nombre="Test1", email="test1@example.com", telefono="+56911111111", puntos=100)
        self.gestor.crear_cliente('premium', nombre="Test2", email="test2@example.com", telefono="+56922222222", nivel_membresia=2)
        
        # Guardar
        self.gestor.guardar_datos()
        
        # Verificar que se crearon los archivos
        self.assertTrue(os.path.exists(self.gestor.persistencia.archivo_json))
        self.assertTrue(os.path.exists(self.gestor.persistencia.archivo_csv))
        
        # Crear nuevo gestor y cargar datos
        gestor2 = GestorClientes()
        gestor2.persistencia.ruta_base = self.ruta_pruebas
        gestor2.persistencia.archivo_json = os.path.join(self.ruta_pruebas, "clientes.json")
        gestor2.cargar_datos()
        
        self.assertEqual(len(gestor2.clientes), 2)


def ejecutar_pruebas():
    #Ejecuta todas las pruebas
    # Crear suite de pruebas
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Agregar todas las clases de prueba
    suite.addTests(loader.loadTestsFromTestCase(TestValidador))
    suite.addTests(loader.loadTestsFromTestCase(TestClienteRegular))
    suite.addTests(loader.loadTestsFromTestCase(TestClientePremium))
    suite.addTests(loader.loadTestsFromTestCase(TestClienteCorporativo))
    suite.addTests(loader.loadTestsFromTestCase(TestGestorClientes))
    
    # Ejecutar pruebas
    runner = unittest.TextTestRunner(verbosity=2)
    resultado = runner.run(suite)
    
    return resultado


if __name__ == '__main__':
    ejecutar_pruebas()