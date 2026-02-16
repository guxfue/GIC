# 🏆 Gestor Inteligente de Clientes (GIC)

Sistema de gestión de clientes desarrollado en Python usando Programación Orientada a Objetos.

## 📋 Descripción

El **Gestor Inteligente de Clientes (GIC)** es una plataforma desarrollada para la empresa SolutionTech que permite gestionar diferentes tipos de clientes con validaciones avanzadas, persistencia de datos y un sistema robusto de manejo de errores.

## ✨ Características

- ✅ **Gestión completa de clientes**: Crear, leer, actualizar y eliminar (CRUD)
- ✅ **Tres tipos de clientes**: Regular, Premium y Corporativo
- ✅ **Validaciones avanzadas**: Email, teléfono y nombre
- ✅ **Persistencia dual**: Almacenamiento en JSON y CSV
- ✅ **Sistema de logs**: Registro de todas las operaciones
- ✅ **Manejo robusto de errores**: Excepciones personalizadas
- ✅ **Pruebas unitarias**: Cobertura completa de funcionalidades
- ✅ **Descuentos dinámicos**: Cálculo polimórfico según tipo de cliente

## 🏗️ Arquitectura del Proyecto
gestor_clientes/
│
├── modelos/ # Clases de dominio
│ ├── init.py
│ ├── cliente.py # Clase base
│ ├── cliente_regular.py # Cliente con puntos
│ ├── cliente_premium.py # Cliente con niveles
│ └── cliente_corporativo.py # Cliente empresarial
│
├── servicios/ # Lógica de negocio
│ ├── init.py
│ ├── gestor_clientes.py # CRUD y operaciones
│ ├── validador.py # Validaciones
│ └── persistencia.py # Archivos JSON/CSV
│
├── excepciones/ # Excepciones personalizadas
│ ├── init.py
│ └── errores.py
│
├── datos/ # Almacenamiento de datos
│ ├── clientes.json
│ ├── clientes.csv
│ └── logs.txt
│
├── tests/ # Pruebas unitarias
│ ├── init.py
│ └── test_clientes.py
│
├── main.py # Punto de entrada
├── requirements.txt
├── .gitignore
└── README.md


## 🚀 Instalación y Uso

### Requisitos previos

- Python 3.8 o superior

### Instalación

```bash
# Clonar o descargar el proyecto
git clone https://github.com/guxfue/GIC.git
cd GIC

# No se requieren dependencias externas
# El proyecto usa solo bibliotecas estándar de Python