
import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Відкрити сторінку авторизації")
    def open(self):
        self.open_url(self.URL)

    @allure.step("Виконати авторизацію користувача")
    def login(self, username, password):
        self.send_keys(self.USERNAME, username)
        self.send_keys(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    @allure.step("Отримати повідомлення про помилку авторизації")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

