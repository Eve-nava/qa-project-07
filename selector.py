from selenium.webdriver.common.by import By

from_field = (By.ID, "from-input")
to_field = (By.ID, "to-input")
button_personal = (By.ID, "personal-btn")
button_taxi = (By.ID, "taxi-btn")
pedir_taxi = (By.ID, "pedir-taxi-btn")
comfort_button = (By.ID, "comfort-btn")


# class UrbanRoutesPage:
from_field = (By.ID, 'from')
to_field = (By.ID, 'to')

# class Taxi_Comfort:
button_personal = (By.XPATH, "//div[@class='mode' and text()='Personal']")
button_taxi = (
By.XPATH, "//div[@class='types-container']//div[contains(@class, 'type') and .//img[contains(@src, 'taxi')]]")
pedir_taxi = (By.CSS_SELECTOR, "button.button.round")
comfort_button = (By.XPATH,
                  "//div[@class='tariff-cards']//div[contains(@class, 'tcard')]//div[@class='tcard-title' and text()='Comfort']")

# class PhoneNumber:
numero_de_telefono = (By.CLASS_NAME, 'np-button')
phone = (By.ID, 'phone')
boton_siguiente = (By.XPATH, "//button[@class='button full' and text()='Siguiente']")
confirmar_codigo = (By.ID, 'code')
boton_confirmar = (By.XPATH, "//button[@class='button full' and text()='Confirmar']")

# class CreditCard:
metodo_de_pago = (By.XPATH, "//div[@class= 'pp-button filled']")
agregar_tarjeta = (By.XPATH, "//div[@class= 'pp-title' and text()= 'Agregar tarjeta']")
numero_tarjeta = (By.ID, 'number')
añadir_codigo = (By.XPATH, "//div[@class= 'card-code-input']//input[@id= 'code']")
activar_boton_agregar = (By.XPATH, "//div[@class='pp-buttons']")
boton_agregar = (By.XPATH, "//button[@class='button full' and text()='Agregar']")
button_closed = (By.XPATH,
                 '//*[@id="root"]/div/div[@class="payment-picker open"]/div[@class="modal"]/div[@class="section active"]/button')

# class Message:
mensaje_al_conductor = mensaje_al_conductor = (
By.XPATH, "//div[@class='input-container']//div[@class='label'][contains(text(), 'Mensaje para el conductor')]")
mensaje_conductor = (By.XPATH, "//div[@class='input-container']/input[@id='comment']")

# class BlanketsAndHandkerchiefs:
mantas_pañuelos = (By.XPATH, "//div[@class='r-sw-container']")
button_switch = (By.XPATH, "//div[@class='switch']//span[@class='slider round']")

# class IceCream:
incrementar_cantidad = (By.CLASS_NAME, 'counter-plus')
contador_helado = (By.CLASS_NAME, 'counter-value')

# class SearchTaxi:
pedir_taxi_button = (
By.XPATH, "//button[@class='smart-button' and span[@class='smart-button-main' and text()='Pedir un taxi']]")

# class WaitingTime:
esperar_taxi = (By.XPATH,
                "//div[@class='order-header-content']//div[@class='order-header-content']//div[@class='order-header-title']//div[@class='order-header-time']//div[@class='order-progress']")