Pre-entrega curso Automatizacion QA.
El proyecto forma parte de la pre-entrega donde se aplican conocimiento aprendidos en la primera mitad del curso. Desde la clase 1 hasta la 8.
Pagina donde se realiza las pruebas atuomatizadas https://www.saucedemo.com
Se automatizaron funciones como
    Login Automático con credenciales válidas.
    Validación de acceso a la página de inventario.
    Verificación de productos visibles y título de página.
    Agregar un producto al carrito y validar el contador.
    Navegar al carrito y comprobar el producto agregado.
Tecnologias que se utilizaron
    Python: Lenguaje principal.
    Selenium WebDriver: Automatización del navegador.
    Pytest: Framework de testing.
    WebDriver Manager: Manejo automático del driver.
    Git & GitHub: Control de versiones y repositorio.
    Pytest-HTML: Generación de reportes HTML.

Instalar dependencias:
    pip install selenium
    pip install pytest
    pip install webdriver-manager
    pip install pytest-html

Ejecutar todos los tests con reporte HTML:
    pytest -v --html=reports/report.html --self-contained-html

Ejecutar un test específico:
    pytest tests/test_inventory.py -v

Estructura del proyecto
Pre-entrega
    ╠═tests
    ║   ╠═test_inventory.py
    ║   ╚═test_login.py
    ║
    ╠═conftest.py
    ╠═readme.md
    ╠═report.html
    ╠═run_test.py
    ╚═utils.py

Mariano Costantino