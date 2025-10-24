from selenium.webdriver.common.by import By
import time

def login(driver):
    driver.get("https://www.saucedemo.com/") #Con el metodo "get" indicamos la direccion URL que deseamos navegar.
    
    # Con el metodo find_element buscamos los elementos por ID
    # Con el metodo send Keys le enviamos los usuarios y password para validar el ingreso
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(3)

