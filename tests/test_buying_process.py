
import allure

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.feature("TechStore - Процес покупки")
@allure.story("Успішне оформлення замовлення")
@allure.severity(allure.severity_level.CRITICAL)
def test_successful_buying_process(driver, attach_screenshot):

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    with allure.step("1. Відкрити сторінку авторизації"):
        login_page.open()

    with allure.step("2. Увійти під успішним користувачем"):
        login_page.login(
            "standard_user",
            "secret_sauce"
        )

    with allure.step("3. Перевірити відкриття каталогу"):
        assert inventory_page.is_opened(), (
            "Каталог товарів не відкрився"
        )

    with allure.step("4. Відсортувати товари за назвою"):
        inventory_page.sort_products_by_name()

    with allure.step("5. Додати рюкзак до кошика"):
        inventory_page.add_backpack_to_cart()

    with allure.step("6. Перейти до кошика"):
        inventory_page.open_cart()

    with allure.step("7. Перевірити наявність товару"):
        assert cart_page.is_product_in_cart(
            "Sauce Labs Backpack"
        ), "Товар відсутній у кошику"

    with allure.step("8. Перейти до оформлення замовлення"):
        cart_page.checkout()

    with allure.step("9. Заповнити дані покупця"):
        checkout_page.fill_customer_information(
            first_name="Test",
            last_name="User",
            postal_code="79000"
        )

        checkout_page.continue_checkout()

    with allure.step("10. Завершити оформлення замовлення"):
        checkout_page.finish_order()

    with allure.step("11. Перевірити успішне замовлення"):
        message = checkout_page.get_confirmation_message()

        assert message == "Thank you for your order!", (
            f"Неправильне повідомлення: {message}"
        )

    attach_screenshot("Successful order")
