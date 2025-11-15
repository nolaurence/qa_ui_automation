from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class MockInterview:
    # 元素定位器 - 使用类变量定义页面元素

    ELON_MUSK = (By.CSS_SELECTOR, '.group:has(img[alt="Elon Musk"]) button:has(svg.lucide-video)')  # [Elon Musk]
    # TODO: other people

    SET_UP_POP_TITLE = (By.XPATH, '//h2[text()="Set Up Your Mock Interview"]')  # "Set Up Your Mock Interview"

    LAUNCH_BUTTON = (By.XPATH, '//button[text()="Launch"]')  # [Launch]

    # mock page
    LOADING_MOCK_PAGE = (By.XPATH, '//h3[text()="Session loading..."]')  # "Session loading..."
    MOCK_PAGE_TITLE = (By.XPATH, '//div[text()="Mock Interview"]')  # "Mock Interview"

    # Leave
    LEAVE_BUTTON = (By.XPATH, '//button[contains(., "Leave")]')  # [Leave]
    LEAVE = (By.XPATH, '//div[@data-slot="dropdown-menu-radio-group"]/div[1]',)  # [Leave]
    END = (By.XPATH, '//div[@data-slot="dropdown-menu-radio-group"]/div[2]')  # [End]

    YES_END_IT = (By.XPATH, '//button[text()="Yes, End it"]')  # [Yes, End it]
    NO_CONTINUE_THIS_SESSION = (By.XPATH, '//button[text()="No, Continue this session"]',)  # No, Continue this session

    # feedback title
    FEEDBACK_TITLE = (By.XPATH, '//div[text()="Well done! You finished your interview with our AI Copilot!"]')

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

    def choose_elon_musk(self):
        """选择elon musk"""
        elon_musk = self.wait_for_element_clickable(self.ELON_MUSK)
        elon_musk.click()

    def launch_mock_interview(self):
        """默认配置，直接launch"""
        launch_button = self.wait_for_element_clickable(self.LAUNCH_BUTTON)
        launch_button.click()

    def check_for_mock_interview(self):
        """判断是否 launch 成功"""
        WebDriverWait(self.driver, 30).until(
            EC.invisibility_of_element_located(self.LOADING_MOCK_PAGE)
        )

        try:
            WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located(self.MOCK_PAGE_TITLE)
            )
            return True
        except TimeoutException:
            return False

    def end_mock_interview(self):
        """结束当前面试 session"""
        leave_button = self.wait_for_element_visible(self.LEAVE_BUTTON)
        leave_button.click()
        end = self.wait_for_element_visible(self.END)
        end.click()
        yes_end_it = self.wait_for_element_clickable(self.YES_END_IT)
        yes_end_it.click()
        time.sleep(3)
        return self

    def check_end_session(self):
        """判断是否结束成功，并且跳转feedback"""
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.FEEDBACK_TITLE)
            )
            return True
        except TimeoutException:
            return False
