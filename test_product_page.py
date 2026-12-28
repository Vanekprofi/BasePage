from pages.product_page import ProductPage


def test_guest_can_add_product_to_basket(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=newYear2019"

    page = ProductPage(browser, link)
    page.open()
    page.should_be_product_page()

    page.add_to_basket()                 # клик → появляется alert с капчей
    page.solve_quiz_and_get_code()       # решаем промо → цена на странице актуализируется

    # берём ДАННЫЕ с той же страницы, а не хардкод
    expected_product_name = page.get_product_name()
    expected_product_price = page.get_product_price()

    # проверяем, что в сообщении корзины именно эти значения
    page.should_be_product_name_in_message(expected_product_name)
    page.should_be_product_price_in_message(expected_product_price)