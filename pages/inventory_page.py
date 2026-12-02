from selenium.webdriver.common.by import By


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.title = (By.CLASS_NAME, "title")
        self.first_add_to_cart_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    def obtener_titulo(self):
        return self.driver.find_element(*self.title).text

    def agregar_primer_producto_al_carrito(self):
        self.driver.find_element(*self.first_add_to_cart_btn).click()

    def obtener_cantidad_carrito(self):
        return self.driver.find_element(*self.cart_badge).text