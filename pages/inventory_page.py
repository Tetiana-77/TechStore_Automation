
import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):

    BACKPACK_BUTTON = (
        By.ID, "add-to-cart-sauce-labs-backpack"
    )

    CART_ICON = (
        By.CLASS_NAME, "shopping_cart_link"
    )

    SORT_DROPDOWN = (
        By.CLASS_NAME, "product_sort_container"
    )

    INVENTORY_TITLE = (
        By.CLASS_NAME, "title"
    )

    @allure.step("Перевірити відкриття каталогу товарів")
    def is_opened(self):
        return self.get_text(self.INVENTORY_TITLE) == "Products"

    @allure.step("Додати Sauce Labs Backpack до кошика")
    def add_backpack_to_cart(self):
        self.click(self.BACKPACK_BUTTON)

    @allure.step("Перейти до кошика")
    def open_cart(self):
        self.click(self.CART_ICON)

    @allure.step("Відсортувати товари за назвою")
    def sort_products_by_name(self):
        dropdown = self.find(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value("az")
