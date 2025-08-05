import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
import time

from pages.product_selection import select_product_and_checkout
from pages.check_filter import checkfilters

@pytest.mark.usefixtures("setup")
class TestHomePage:


    def test_logo_presence(self):
        self.driver.get("https://www.zarayamin.com/")
        time.sleep(2)
        logo = self.driver.find_element(
            By.CSS_SELECTOR,
            ".header__heading-logo.w-100.h-auto.ver-alg-mid.d-inline-block"
        )

        assert logo.is_displayed(), " Logo is not visible on the homepage"

        logo.click()
        time.sleep(2)
        assert "zarayamin.com" in self.driver.current_url, "Clicking logo did not redirect to homepage"

        #select_product_and_checkout(self.driver)
        checkfilters(self.driver)
    # def test_click_header_links_and_return(self):
    #     wait = WebDriverWait(self.driver, 3)
    #
    #     links_to_test = [
    #         ("NEW ARRIVALS", 1),
    #         ("LEGACY ART", 2),
    #         ("EASTERN WEAR", 3),
    #         ("CLARA LUXURY PRET", 4)
    #     ]
    #
    #     for link_text, position in links_to_test:
    #         print(f"\n Testing link: {link_text}")
    #
    #
    #         link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, link_text)))
    #         link.click()
    #
    #
    #         wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    #
    #         # Basic validation
    #         assert link_text.lower() in self.driver.page_source.lower(), f" '{link_text}' page content not found"
    #         print(f" Navigated to {link_text} page.")
    #
    #
    #         self.driver.back()
    #
    #
    #         wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".header__heading-logo")))
    #         print(" Returned to homepage.")
    #
    #
    # def test_check_footer(self):
    #
    #             time.sleep(2)
    #
    #             footer_links = {
    #                 "Contact": "Contact",
    #                 "Delivery, Returns & Exchanges": "Delivery, Returns & Exchanges",
    #                 "Terms & Conditions": "Terms & Conditions",
    #                 "Privacy Policy": "Privacy Policy"
    #             }
    #
    #             for name, link_text in footer_links.items():
    #                 try:
    #                     link = self.driver.find_element(By.LINK_TEXT, link_text)
    #                     assert link.is_displayed(), f" {name} link not visible"
    #                     print(f"{name} link is visible.")
    #                     link.click()
    #                     time.sleep(2)
    #                     self.driver.back()
    #                     time.sleep(2)
    #                 except Exception as e:
    #                     print(f" Error with {name} link: {e}")
    #                     assert False, f"{name} link test failed."
    #
    #             # Fill newsletter form
    #             try:
    #                 email_input = self.driver.find_element(By.XPATH,
    #                                                        "//input[@id='NewsletterForm--sections--24473282576674__footer-1']")
    #                 email_input.clear()
    #                 email_input.send_keys("khurram9735@gmail.com")
    #                 print(" Email entered in newsletter field.")
    #
    #                 submit_btn = self.driver.find_element(By.XPATH,
    #                                                       "//button[@id='Subscribe--sections--24473282576674__footer-1']")
    #                 submit_btn.click()
    #                 print("Newsletter subscription submit button clicked.")
    #
    #                 time.sleep(3)  # Adjust this or use WebDriverWait if needed
    #             except Exception as e:
    #                 print(f" Newsletter submission failed: {e}")
    #                 assert False, "Newsletter form test failed."

                    #select_product_and_checkout(driver)