# 🧪 Automatización de Pruebas Web - SauceDemo (Pre-entrega)

Proyecto de automatización de pruebas funcionales End-to-End (E2E) sobre la plataforma de comercio electrónico **SauceDemo** (`https://www.saucedemo.com/`), desarrollado en Python utilizando **Selenium WebDriver**, **Pytest** y el patrón de diseño **Page Object Model (POM)**.

---

## 👤 Datos del Alumno

* **Nombre y Apellido:** Damián Monzoncillo
* **Curso / Programa:** Talento Tech - Entrenamiento Automatizado (QA Automation)
* **Repositorio:** `preentregaDamianMonzoncillo`

---

## 🛠️ Tecnologías y Herramientas Utilizadas

* **Lenguaje:** Python 3.15
* **Framework de Testing:** Pytest
* **Automatización de Navegador:** Selenium WebDriver (Google Chrome)
* **Reportes de Ejecución:** `pytest-html`
* **Patrón de Diseño:** Page Object Model (POM)
* **Control de Versiones:** Git & GitHub

---

## 📁 Estructura del Proyecto

```text
preentregaDamianMonzoncillo/
│
├── pages/                      # Clases Page Object (elementos y acciones por pantalla)
│   ├── login_page.py           # Mapeo y métodos de la página de inicio de sesión
│   └── inventory_page.py       # Mapeo y métodos del catálogo de productos y carrito
│
├── tests/                      # Casos de prueba automatizados
│   └── test_saucedemo.py       # Suite de pruebas funcionales (Login, Catálogo y Carrito)
│
├── reports/                    # Reportes generados tras la ejecución
│   └── reporte.html            # Reporte visual autocontenido de resultados Pytest
│
├── requirements.txt            # Dependencias del proyecto
└── README.md                   # Documentación del proyecto
git clone [https://github.com/](https://github.com/)<TU-USUARIO>/preentregaDamianMonzoncillo.git
cd preentregaDamianMonzoncillo
pip install -r requirements.txt
pytest tests/test_saucedemo.py -v --html=reports/reporte.html --self-contained-html
