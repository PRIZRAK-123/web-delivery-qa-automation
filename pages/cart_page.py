from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CHECKOUT_BTN = (By.CSS_SELECTOR, "[data-test='checkout']")
    
    # Поля формы доставки
    FIRST_NAME = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST_NAME = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL_CODE = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE_BTN = (By.CSS_SELECTOR, "[data-test='continue']")
    FINISH_BTN = (By.CSS_SELECTOR, "[data-test='finish']")
    SUCCESS_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def add_product_and_checkout(self, first_name, last_name, zip_code):
        self.click(self.ADD_TO_CART_BTN)
        self.click(self.CART_LINK)
        self.click(self.CHECKOUT_BTN)
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, zip_code)
        self.click(self.CONTINUE_BTN)
        self.click(self.FINISH_BTN)

    def get_success_message(self):
        return self.find(self.SUCCESS_HEADER).text