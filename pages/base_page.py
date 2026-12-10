
import allure

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Відкрити сторінку: {url}")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Знайти елемент: {locator}")
    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Натиснути на елемент: {locator}")
    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step("Отримати текст елемента: {locator}")
    def get_text(self, locator):
        return self.find(locator).text

    @allure.step("Ввести текст в поле: {locator}")
    def send_keys(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Перевірити наявність елемента: {locator}")
    def is_visible(self, locator):
        try:
            self.find(locator)
            return True
        except Exception:
            return False
