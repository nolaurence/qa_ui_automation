from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # 元素定位器 - 使用类变量定义页面元素
    SIGN_UP_BUTTON = (By.XPATH, "//button[text()='Sign up']")  # [Sign up]
    SIGN_IN_LINK = (By.LINK_TEXT, "Sign in")  # [Sign in]
    USERNAME_INPUT = (By.ID, "identifier-field")  # [Email address]
    USERNAME_CONTINUE = (By.CSS_SELECTOR, ".cl-internal-1pnppin button")  # [Email continue]
    PASSWORD_INPUT = (By.ID, "password-field")  # [password]
    PASSWORD_CONTINUE = (By.CSS_SELECTOR, ".cl-formButtonPrimary")  # [password continue]

    USER_BUTTON_BOX = (By.CSS_SELECTOR, ".aspect-square")
    SIGN_OUT = (By.XPATH, "//span[text()='Sign out']")
    POP_AFTER_LOGOUT = (By.XPATH, '//h1[text()="Sign in to Final Round AI"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # 创建一个等待对象，超时时间为10秒

    # 基本方法 - 等待元素可见
    def wait_for_element_visible(self, locator):
        """等待元素可见"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    # 基本方法 - 等待元素可点击
    def wait_for_element_clickable(self, locator):
        """等待元素可点击"""
        return self.wait.until(EC.element_to_be_clickable(locator))

    # 页面特定方法 - 去登录页面
    def go_to_login_panel(self):
        """去登录页面"""
        get_start_for_free_button = self.wait_for_element_clickable(self.SIGN_UP_BUTTON)
        get_start_for_free_button.click()  # 点击[Get Started For Free]
        sign_in_link = self.wait_for_element_visible(self.SIGN_IN_LINK)
        sign_in_link.click()
        return self

    # 页面特定方法 - 输入用户名
    def enter_username(self, username):
        """输入用户名"""
        username_element = self.wait_for_element_visible(self.USERNAME_INPUT)
        username_element.clear()  # 清除输入框
        username_element.send_keys(username)  # 输入用户名
        username_continue = self.wait_for_element_clickable(self.USERNAME_CONTINUE)
        username_continue.click()
        return self

    # 页面特定方法 - 输入密码
    def enter_password(self, password):
        """输入密码"""
        password_element = self.wait_for_element_visible(self.PASSWORD_INPUT)
        password_element.clear()  # 清除输入框
        password_element.send_keys(password)  # 输入密码
        return self

    # 页面特定方法 - 点击登录按钮
    def click_login(self):
        """点击登录按钮"""
        login_button = self.wait_for_element_clickable(self.PASSWORD_CONTINUE)
        login_button.click()
        return self

    # 组合方法 - 执行登录操作
    def login(self, username, password):
        """执行登录操作"""
        self.go_to_login_panel()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def logout(self):
        """执行登出操作"""
        user_button_box = self.wait_for_element_clickable(self.USER_BUTTON_BOX)
        user_button_box.click()
        sign_out = self.wait_for_element_clickable(self.SIGN_OUT)
        sign_out.click()
        return self

    # 验证方法 - 检查是否登录成功
    def is_login_successful(self):
        """检查是否登录成功"""
        try:
            # 等待URL变化或特定元素出现
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.USER_BUTTON_BOX)
            )
            return True
        except TimeoutException:
            return False

    # 验证方法 - 检查是否登出成功
    def is_logout_successful(self):
        """检查是否登出成功"""
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.POP_AFTER_LOGOUT)
            )
            return True
        except TimeoutException:
            return False
