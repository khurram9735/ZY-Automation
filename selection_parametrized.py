import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from utils.custom_logger import setup_logger  # Assumes you have a reusable logger setup

logger = setup_logger("product_log", "logs/product_selection.log")

def select_product_and_checkout(driver, email, country, first_name, last_name, address, street, city, postal_code, phone):
    try:
        logger.info("Navigating to NEW ARRIVALS")
        driver.find_element(By.LINK_TEXT, "NEW ARRIVALS").click()
        time.sleep(2)

        logger.info("Selecting the first product")
        driver.find_element(By.CSS_SELECTOR, "a.card-link").click()
        time.sleep(2)

        logger.info("Selecting size: Medium")
        driver.find_element(
            By.XPATH, "//label[@for='option-9661004480802-Size-1']//span[@class='text'][normalize-space()='M']"
        ).click()
        time.sleep(1)

        logger.info("Setting quantity to 1")
        qty_input = driver.find_element(By.XPATH, "//input[@id='quantity-9661004480802']")
        driver.execute_script("arguments[0].value = arguments[1];", qty_input, "1")
        time.sleep(1)

        logger.info("Clicking Add to Cart")
        driver.find_element(By.XPATH, "(//button[@id='product-add-to-cart'])[1]").click()
        time.sleep(2)

        logger.info("Waiting for sidebar popup")
        assert driver.find_element(By.XPATH, "//div[@id='halo-cart-sidebar']//div[@class='halo-sidebar-header text-left']").is_displayed()

        logger.info("Clicking Checkout in sidebar")
        driver.find_element(By.XPATH, "//button[@id='cart-sidebar-checkout']").click()
        time.sleep(4)

        logger.info("Filling in checkout form")
        driver.find_element(By.ID, "email").send_keys(email)

        country_select = Select(driver.find_element(By.ID, "select0"))
        country_select.select_by_visible_text(country)

        driver.find_element(By.ID, "TextField0").send_keys(first_name)
        driver.find_element(By.ID, "TextField1").send_keys(last_name)
        driver.find_element(By.ID, "TextField2").send_keys(address)
        driver.find_element(By.ID, "TextField3").send_keys(street)
        driver.find_element(By.ID, "TextField4").send_keys(city)
        driver.find_element(By.ID, "TextField5").send_keys(postal_code)
        driver.find_element(By.ID, "TextField6").send_keys(phone)

        logger.info("Checking save shipping info checkbox")
        driver.find_element(By.ID, "save_shipping_information").click()
        time.sleep(1)

        logger.info("Selecting payment method (manual payment)")
        driver.find_element(By.ID, "basic-manualPayment-132209869090").click()
        time.sleep(1)

        logger.info("Clicking final checkout pay button")
        driver.find_element(By.ID, "checkout-pay-button").click()

        logger.info("Product selection and checkout completed successfully.")

    except Exception as e:
        logger.error(f"Error during product selection and checkout: {e}")
        raise