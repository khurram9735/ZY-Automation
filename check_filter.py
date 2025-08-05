import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.logger import get_custom_logger
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
log_path = 'E:\\Project-ZY-Automation\\Automation Scripts\\logs\\product_selection.log'
logger = get_custom_logger("product_selection", log_path)


def checkfilters(driver):
    try:
        logger.info("Navigating to 'NEW ARRIVALS' page.")
        driver.find_element(By.LINK_TEXT, "NEW ARRIVALS").click()
        time.sleep(2)

        try:
            logger.info("Waiting for 'In stock' checkbox to be present in DOM.")
            wait = WebDriverWait(driver, 5)
            in_stock_checkbox = wait.until(
                EC.presence_of_element_located((By.ID, "Filter-Availability-1"))
            )

            logger.info("Scrolling into view and clicking 'In stock' checkbox via JavaScript.")
            driver.execute_script("arguments[0].scrollIntoView(true);", in_stock_checkbox)
            driver.execute_script("arguments[0].click();", in_stock_checkbox)
            time.sleep(2)

        except TimeoutException:
            logger.error("In stock checkbox did not appear within timeout.")
        except Exception as e:
            logger.error(f"Error clicking 'In stock' checkbox: {e}")


            try:
                logger.info("Setting price filter from 0 to 5999.")

                # Wait until both range sliders are present
                wait = WebDriverWait(driver, 5)
                min_slider = wait.until(EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "input.filter__price_min[type='range']")
                ))
                max_slider = wait.until(EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "input.filter__price_max[type='range']")
                ))


                driver.execute_script("arguments[0].value = 0;", min_slider)
                driver.execute_script("arguments[1].value = 5999;", max_slider)


                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", min_slider)
                driver.execute_script("arguments[1].dispatchEvent(new Event('change', { bubbles: true }));", max_slider)

                time.sleep(4)
                logger.info("Price range filter applied: 0 to 5999.")

            except Exception as e:
                logger.error(f"Error setting price range filter: {e}")



        logo = driver.find_element(
            By.CSS_SELECTOR,
            ".header__heading-logo.w-100.h-auto.ver-alg-mid.d-inline-block"
        )

        assert logo.is_displayed(), " Logo is not visible on the homepage"

        logo.click()
        time.sleep(2)



    except Exception as e:
        logger.error(f"Error during product filter and navigation: {str(e)}")
        raise