from pages.login_page import LoginPage
from pages.cart_page import CartPage

def test_ecommerce_flow(driver):
    login_page = LoginPage(driver)
    cart_page = CartPage(driver)

    # 1. Открываю сайт и авторизуемся
    login_page.open("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # 2. Добавляю товар и оформляем заказ
    cart_page.add_product_and_checkout("Ivan", "Ivanov", "123456")

    # 3. Проверяю результат (Assertion)
    assert cart_page.get_success_message() == "Thank you for your order!"