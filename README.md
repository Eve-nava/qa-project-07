# QA Project 07 - Urban Routes

Este proyecto forma parte del bootcamp de QA Engineering en TripleTen. El objetivo es probar la funcionalidad del sistema de transporte Urban Routes mediante pruebas automatizadas con Selenium WebDriver en Python.

---

## 🚗 Funcionalidad probada

Las pruebas cubren el flujo completo de solicitud de taxi Comfort:

- Ingreso de dirección de origen y destino
- Selección de tarifa Comfort
- Ingreso de número de teléfono
- Agregado de tarjeta bancaria
- Envío de mensaje al conductor
- Solicitud de cobija y pañuelos
- Solicitud de 2 helados
- Espera de asignación de conductor

---

## 🛠 Tecnologías y herramientas

- Python 3
- Selenium WebDriver
- Pytest
- Google Chrome + ChromeDriver
- Git + GitHub

---

## 📁 Estructura del proyecto

qa-project-07/
│
├── data.py # Datos de prueba (direcciones, teléfono, tarjeta, etc.)
├── main.py # Clases de página y lógica de automatización
├── selector.py # Selectores para elementos web
├── test-urban-routes.py # Pruebas automatizadas con Pytest
└── README.md # Este archivo

---

## ▶️ Cómo ejecutar las pruebas

1. Asegúrate de tener Python y los paquetes necesarios instalados:

```bash
pip install -r requirements.txt
pytest test-urban-routes.py

Asegúrate de tener chromedriver correctamente configurado en tu PATH.

✨ Autor
Evelyn Nava García
📍 QA Manual Tester | Analista de Calidad de Software
✉️ evelynnava1230@gmail.com

