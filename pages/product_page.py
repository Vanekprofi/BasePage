import math
from selenium.common.exceptions import NoAlertPresentException
from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    
    def solve_quiz_and_get_code(self):
        """Решает математическую капчу в alert-окне."""
        alert = self.browser.switch_to.alert
        x = alert.text.split(" ")[2]
        answer = str(math.log(abs((12 * math.sin(float(x))))))
        alert.send_keys(answer)
        alert.accept()
        try:
            alert = self.browser.switch_to.alert
            print(f"Your code: {alert.text}")
            alert.accept()
        except NoAlertPresentException:
            print("No second alert presented")

    def add_to_basket(self):
        self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON).click()

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_TITLE).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def should_be_product_name_in_message(self, expected_product_name):
        name_in_message = self.browser.find_element(*ProductPageLocators.BASKET_SUCCESS).text
        assert expected_product_name == name_in_message, \
            f"Название не совпало. На странице: '{expected_product_name}', в сообщении: '{name_in_message}'"

    def should_be_product_price_in_message(self, expected_product_price):
        price_in_message = self.browser.find_element(*ProductPageLocators.BASKET_PRICE).text
        assert expected_product_price == price_in_message, \
            f"Цена не совпала. На странице: '{expected_product_price}', в сообщении: '{price_in_message}'"

    def should_be_product_page(self):
        assert self.is_element_present(*ProductPageLocators.ADD_TO_BASKET_BUTTON), \
            "Кнопки Add to basket нет — это не страница товара"