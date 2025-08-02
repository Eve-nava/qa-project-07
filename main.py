import data
import time
import selector
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = selector.from_field
    to_field = selector.to_field

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def step_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)


class Taxi_Comfort:
    button_personal = selector.button_personal
    button_taxi = selector.button_taxi
    pedir_taxi = selector.pedir_taxi
    comfort_button = selector.comfort_button

    def __init__(self, driver):
        self.driver = driver

    def click_personal(self):
        self.driver.find_element(*self.button_personal).click()

    def click_taxi(self):
        self.driver.find_element(*self.button_taxi).click()

    def click_select_taxi(self):
        self.driver.find_element(*self.pedir_taxi).click()

    def click_button_taxi(self):
        self.driver.find_element(*self.comfort_button).click()

    def pedir_taxi_comfort(self):
        self.click_personal()
        self.click_taxi()
        self.click_select_taxi()
        self.click_button_taxi()
        return "comfort"


class PhoneNumber:
    numero_de_telefono = selector.numero_de_telefono
    phone = selector.phone
    boton_siguiente = selector.boton_siguiente
    confirmar_codigo = selector.confirmar_codigo
    boton_confirmar = selector.boton_confirmar

    def __init__(self, driver):
        self.driver = driver

    def click_phone_number(self):
        self.driver.find_element(*self.numero_de_telefono).click()

    def set_phone(self, phone_number):
        self.driver.find_element(*self.phone).send_keys(phone_number)

    def get_phone(self):
        return self.driver.find_element(*self.phone).get_property('value')

    def click_siguiente(self):
        self.driver.find_element(*self.boton_siguiente).click()

    def fill_confirmar(self, codigo):
        self.driver.find_element(*self.confirmar_codigo).send_keys(codigo)

    def click_button_confirmar(self):
        self.driver.find_element(*self.boton_confirmar).click()

    def phone_number(self, phone_number):
        self.click_phone_number()
        self.set_phone(phone_number)
        self.get_phone()
        self.click_siguiente()
        self.fill_confirmar(retrieve_phone_code(self.driver))
        self.click_button_confirmar()


class CreditCard:
    metodo_de_pago = selector.metodo_de_pago
    agregar_tarjeta = selector.agregar_tarjeta
    numero_tarjeta = selector.numero_tarjeta
    añadir_codigo = selector.añadir_codigo
    activar_boton_agregar = selector.activar_boton_agregar
    boton_agregar = selector.boton_agregar
    button_closed = selector.button_closed

    def __init__(self, driver):
        self.driver = driver

    def click_metodo(self):
        self.driver.find_element(*self.metodo_de_pago).click()

    def click_agregar_tarjeta(self):
        self.driver.find_element(*self.agregar_tarjeta).click()

    def fill_card_number(self, card_number):
        self.driver.find_element(*self.numero_tarjeta).send_keys(card_number)

    def add_code(self, card_code):
        self.driver.find_element(*self.añadir_codigo).send_keys(card_code)

    def click_outside_model(self):
        self.driver.find_element(*self.activar_boton_agregar).click()

    def click_button_agregar(self):
        self.driver.find_element(*self.boton_agregar).click()

    def close_button_selector(self):
        self.driver.find_element(*self.button_closed).click()

    def card_number(self):
        self.click_metodo()
        self.click_agregar_tarjeta()
        tarjeta = data.card_number
        self.fill_card_number(tarjeta)
        codigo = data.card_code
        self.add_code(codigo)
        self.click_outside_model()
        self.click_button_agregar()
        self.close_button_selector()
        return tarjeta, codigo


class Message:
    mensaje_al_conductor = selector.mensaje_al_conductor
    mensaje_conductor = selector.mensaje_conductor

    def __init__(self, driver):
        self.driver = driver

    def send_message_to_driver(self, message):
        self.driver.find_element(*self.mensaje_conductor).send_keys(message)

    def message_conductor(self, message):
        self.send_message_to_driver(message)
        return message


class BlanketsAndHandkerchiefs:
    mantas_pañuelos = selector.mantas_pañuelos
    button_switch = selector.button_switch

    def __init__(self, driver):
        self.driver = driver

    def click_mantas_pañuelos(self):
        self.driver.find_element(*self.mantas_pañuelos).click()

    def click_switch(self):
        self.driver.find_element(*self.button_switch).click()

    def request_requirements(self):
        self.click_mantas_pañuelos()
        self.click_switch()
        return "Mantas y pañuelos"


class IceCream:
    incrementar_cantidad = selector.incrementar_cantidad
    contador_helado = selector.contador_helado

    def __init__(self, driver):
        self.driver = driver

    def click_helado(self):
        helado_element = self.driver.find_element(*self.incrementar_cantidad)
        actions = ActionChains(self.driver)
        actions.double_click(
            helado_element).perform()  # Utilizas la variable que contiene el elemento para hacer doble clic

    def obtener_cantidad_helado(self):
        return self.driver.find_element(*self.contador_helado).text

    def cantidad_helado(self):
        self.click_helado()
        self.obtener_cantidad_helado()


class SearchTaxi:
    pedir_taxi_button = selector.pedir_taxi_button

    def __init__(self, driver):
        self.driver = driver

    def click_search_taxi(self):
        self.driver.find_element(*self.pedir_taxi_button).click()

    def search_taxi(self):
        self.click_search_taxi()


class WaitingTime:
    pedir_taxi_button = selector.pedir_taxi_button

    def __init__(self, driver):
        self.driver = driver

    def waiting_time(self):
        try:
            WebDriverWait(self.driver, 30).until(
                EC.presence_of_element_located(self.pedir_taxi_button)
            )
            return True
        except TimeoutException:
            return False

    def time_espera_conductor(self):
        return self.waiting_time()
