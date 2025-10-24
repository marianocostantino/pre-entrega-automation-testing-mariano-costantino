import pytest

#Creamos una lista con las rutas de los test a correr
test_files  = [
    "tests/test_login.py",
    "tests/test_inventory.py"
]


pytest_args = test_files + ["--html=report.html","--self-contained-html","-v"]

pytest.main(pytest_args)