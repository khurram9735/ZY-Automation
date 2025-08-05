import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.logger import get_custom_logger
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

log_path = 'E:\\Project-ZY-Automation\\Automation Scripts\\logs\\product_selection.log'
logger = get_custom_logger("product_selection", log_path)

def select_product_and_checkout(driver):
    try:
        logger.info("Navigating to 'NEW ARRIVALS' page.")
        driver.find_element(By.LINK_TEXT, "NEW ARRIVALS").click()
        time.sleep(2)

        logger.info("Selecting the first product.")
        driver.find_element(By.CSS_SELECTOR, "a.card-link").click()
        time.sleep(2)

        logger.info("Selecting Medium size.")
        driver.find_element(
            By.XPATH, "//label[@for='option-9661004480802-Size-1']//span[@class='text'][normalize-space()='M']"
        ).click()
        time.sleep(1)

        logger.info("Setting quantity to 1.")
        qty_input = driver.find_element(By.XPATH, "//input[@id='quantity-9661004480802']")
        driver.execute_script("arguments[0].value = arguments[1];", qty_input, "1")
        time.sleep(1)

        logger.info("Clicking 'Add to Cart'.")
        driver.find_element(By.XPATH, "(//button[@id='product-add-to-cart'])[1]").click()
        time.sleep(2)

        logger.info("Waiting for sidebar popup.")
        sidebar = driver.find_element(By.XPATH, "//div[@id='halo-cart-sidebar']//div[@class='halo-sidebar-header text-left']")
        assert sidebar.is_displayed(), "Sidebar popup not visible"
        logger.info("Sidebar popup is visible.")

        logger.info("Clicking 'Checkout' button.")
        driver.find_element(By.XPATH, "//button[@id='cart-sidebar-checkout']").click()
        time.sleep(2)

        # ------ Fill Checkout Form -------
        logger.info("Filling email.")
        driver.find_element(By.ID, "email").send_keys("khurram@gmail.com")
        wait = WebDriverWait(driver, 5)

        country_dropdown = wait.until(EC.presence_of_element_located((By.NAME, "countryCode")))

        logger.info("Selecting country 'Pakistan'.")
        country_select = Select(country_dropdown)
        country_select.select_by_value("PK")
        time.sleep(2)


        logger.info("Filling first name.")
        first_name_input = wait.until(EC.presence_of_element_located((By.NAME, "firstName")))
        logger.info("Filling first name...")
        first_name_input.send_keys("khurram")
        time.sleep(4)
        logger.info("Filling last name.")
        driver.find_element(By.NAME, "lastName").send_keys("khan")
        time.sleep(2)
        logger.info("Filling address.")
        driver.find_element(By.NAME, "address1").send_keys("House no ABC Karachi")
        time.sleep(2)
        logger.info("Filling street.")
        driver.find_element(By.NAME, "address2").send_keys("Street 3")
        time.sleep(2)
        logger.info("Filling city.")
        driver.find_element(By.NAME, "city").send_keys("Pakistan")
        time.sleep(2)
        logger.info("Filling postal code.")
        driver.find_element(By.NAME, "postalCode").send_keys("756564")
        time.sleep(2)
        logger.info("Filling phone number.")
        driver.find_element(By.NAME, "phone").send_keys("3234567890")
        time.sleep(2)
        logger.info("Ticking 'Save shipping information'.")
        driver.find_element(By.NAME, "save_shipping_information").click()
        time.sleep(2)
        logger.info("Selecting payment method (manual payment).")
        driver.find_element(By.ID, "basic-manualPayment-132209869090").click()
        time.sleep(2)
        # logger.info("Clicking final 'Pay' button.")
        # driver.find_element(By.ID, "checkout-pay-button").click()
        time.sleep(2)
        logger.info("Checkout process completed.")

    except Exception as e:
        logger.error(f"Checkout failed: {str(e)}")
        raise
