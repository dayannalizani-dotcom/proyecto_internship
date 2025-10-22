from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError
import sys

URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def run_task():
    """
    Automatiza el inicio de sesión en saucedemo.com,
    verifica que haya productos disponibles y reporta el primero.
    """
    try:
        with sync_playwright() as p:
            # Inicia el navegador (modo headless=True para ocultarlo)
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            # Ir al sitio web
            page.goto(URL, timeout=20000)

            # Completar formulario de inicio de sesión
            page.wait_for_selector("input#user-name", timeout=10000)
            page.fill("input#user-name", USERNAME)
            page.fill("input#password", PASSWORD)
            page.click("input#login-button")

            # Verificar que cargó la lista de productos
            page.wait_for_selector(".inventory_list", timeout=10000)

            # Tomar el nombre y precio del primer producto
            first_item = page.query_selector(".inventory_item")
            if not first_item:
                print("Error: No se encontraron productos.")
                return 1

            name = first_item.query_selector(".inventory_item_name").inner_text().strip()
            price = first_item.query_selector(".inventory_item_price").inner_text().strip()
            print(f"Éxito: Producto encontrado -> {name} | Precio: {price}")

            # Cerrar navegador
            context.close()
            browser.close()
            return 0

    except PlaywrightTimeoutError as e:
        print("Error de tiempo de carga:", str(e))
        return 2
    except Exception as e:
        print("Error inesperado:", str(e))
        return 3

if __name__ == "__main__":
    sys.exit(run_task())