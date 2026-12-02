import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def driver():
    options = Options()
    # Evita ventanas emergentes de contraseñas de Chrome
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login_exitoso(driver):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.iniciar_sesion("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url


def test_catalogo_y_carrito(driver):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.iniciar_sesion("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.obtener_titulo() == "Products"

    inventory_page.agregar_primer_producto_al_carrito()
    assert inventory_page.obtener_cantidad_carrito() == "1"