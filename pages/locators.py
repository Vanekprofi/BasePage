from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")


class ProductPageLocators:
    # кнопка «Add to basket»
    ADD_TO_BASKET_BUTTON = (By.CSS_SELECTOR, "button.btn-add-to-basket")
    # заголовок товара на странице
    PRODUCT_TITLE = (By.CSS_SELECTOR, "div.product_main h1")
    # цена товара на странице
    PRODUCT_PRICE = (By.CSS_SELECTOR, "div.product_main p.price_color")
    # название товара в сообщении «... has been added to your basket»
    BASKET_SUCCESS = (By.CSS_SELECTOR, "div.alertinner strong")
    # цена в этом же сообщении корзины
    BASKET_PRICE = (By.CSS_SELECTOR, "div.alertinner p strong")