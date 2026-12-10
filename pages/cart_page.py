
import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):

    ITEM_NAMES = (
        By.CLASS_NAME, "inventory_item_name"
    )

    CHECKOUT_BUTTON = (
        By.ID, "checkout"
    )

    CART_TITLE = (
        By.CLASS_NAME, "title"
    )

    @allure.step("Перевірити наявність товару в кошику")
    def is_product_in_cart(self, product_name):
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.ITEM_NAMES, product_name
            )
        )

        products = self.driver.find_elements(
            *self.ITEM_NAMES
        )

        return any(
            product.text == product_name
            for product in products
        )

    @allure.step("Отримати назви товарів у кошику")
    def get_cart_products(self):
        self.wait.until(
            EC.visibility_of_element_located(
                self.ITEM_NAMES
            )
        )

        products = self.driver.find_elements(
            *self.ITEM_NAMES
        )

        return [product.text for product in products]

    @allure.step("Натиснути кнопку Checkout")
    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
