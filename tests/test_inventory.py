from selenium.webdriver.common.by import By
from selenium import webdriver


def test_inventory(login_in_driver):
    try:
        driver = login_in_driver

        assert driver.title == "Swag Labs" #Validamos el titulo de la web

        #Validar que existen productos en el inventario.
        products = driver.find_elements(By.CLASS_NAME, "inventory_item") #Buscamos el elemento por el nombre de la clase.
        print(f'Se encontraron {len(products)} productos.')
        assert len(products) > 0, "No hay productos visibles en la pagina" #Validamos que la longitud de la variable sea mayr a cero.

        #Agregar producto al carrito
        products[0].find_element(By.TAG_NAME, 'button').click() #Buscamos el elemento boton y utilizamos el evento click
        badge = driver.find_element(By.CLASS_NAME,'shopping_cart_badge').text
        assert badge == '1'
        print('Carrito OK →', badge)

        
    except Exception as e:
        print(f"Error en test_inventory: {e}")
        raise
    finally:
        driver.quit()
