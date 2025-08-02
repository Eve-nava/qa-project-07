import main
import time
import data
from selenium import webdriver


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.get(data.urban_routes_url)
        cls.routes_page = main.UrbanRoutesPage(cls.driver)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        time.sleep(2)
        routes_page = main.UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.step_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_comfort_tariff(self):
        pedir_taxi = main.Taxi_Comfort(self.driver)
        actual_tariff = pedir_taxi.pedir_taxi_comfort()
        expected_tariff = "comfort"
        assert expected_tariff == actual_tariff, f"La tarifa esperada {expected_tariff} no coincide con la tarifa {actual_tariff}"

    def test_phone_number(self):
        phone = main.PhoneNumber(self.driver)
        number = data.phone_number
        phone.phone_number(number)
        entered_phone = phone.get_phone()
        expected_phone = number
        assert entered_phone == expected_phone, f"EL número ingresado{entered_phone} no coincide con el numero{expected_phone}"

    def test_credit_card(self):
        credit = main.CreditCard(self.driver)
        entered_number, entered_code = credit.card_number()
        expected_number = data.card_number
        expected_code = data.card_code
        assert entered_number == expected_number, f"El número de tarjeta de crédito ingresado {entered_number} no coincide con el número de tarjeta de crédito esperado {expected_number}"
        assert entered_code == expected_code, f"El código de la tarjeta de crédito ingresado {entered_code} no coincide con el código de tarjeta de crédito esperado {expected_code}"

    def test_message_to_driver(self):
        driver = main.Message(self.driver)
        message = data.message_for_driver
        entered_message = driver.message_conductor(message)
        expected_message = data.message_for_driver
        assert entered_message == expected_message, f"El mensaje ingresado '{entered_message}' no coincide con el mensaje esperado '{expected_message}'"

    def test_requisitos_del_pedido(self):
        requests = main.BlanketsAndHandkerchiefs(self.driver)
        actual_checkbox = requests.request_requirements()
        expected_checkbox = "Mantas y pañuelos"
        assert expected_checkbox == actual_checkbox, f"El nombre del checkbox esperado '{expected_checkbox}' no coincide con el actual '{actual_checkbox}'"

    def test_ice_cream(self):
        ice_cream = main.IceCream(self.driver)
        ice_cream.cantidad_helado()  # Hacer doble clic en el botón de helado
        cantidad = ice_cream.obtener_cantidad_helado()
        assert cantidad == "2", f"La cantidad de helado no es 2, es {cantidad}"

    def test_search_taxi(self):
        taxi = main.SearchTaxi(self.driver)
        taxi.search_taxi()
        expected_button_taxi = "Pedir un taxi"
        actual_button_text = self.driver.find_element(*taxi.pedir_taxi_button).text
        assert expected_button_taxi in actual_button_text, f"El texto esperado '{expected_button_taxi}' no está presente en el actual '{actual_button_text}'"

    def test_waiting_time(self):
        time = main.WaitingTime(self.driver)
        actual_waiting_time = time.time_espera_conductor()
        assert actual_waiting_time, "El elemento esperado no está presente, se ha excedido el tiempo de espera"

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()