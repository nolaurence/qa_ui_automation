from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from pathlib import Path
from datetime import datetime


class InterviewCopilot:
    # 元素定位器 - 使用类变量定义页面元素

    # 四个主要功能
    GENERAL_INTERVIEW = (
        By.XPATH,
        '//h3[text()="General Interview"]',
    )  # [General Interview]
    CODING_COPILOT = (By.XPATH, '//h3[text()="Coding Copilot"]')  # [Coding Copilot]
    HIREVUE_INTERVIEW = (
        By.XPATH,
        '//h3[text()="HireVue Interview"]',
    )  # [HireVue Interview]
    PHONE_INTERVIEW = (By.XPATH, '//h3[text()="Phone Interview"]')  # [Phone Interview]

    # 主页选择角色
    MY_ROLE_IS = (
        By.XPATH,
        '//button[normalize-space()="Software Engineer"]',
    )  # [My Role Is]
    ROLE_SOFTWARE_ENGINEER = (
        By.XPATH,
        '//div[@data-slot="command-item"][1]',
    )  # [Software Engineer]
    ROLE_SOFTWARE_DEVELOPER = (
        By.XPATH,
        '//div[@data-slot="command-item"][2]',
    )  # [Software Developer]
    ROLE_FRONTEND_DEVELOPER = (
        By.XPATH,
        '//div[@data-slot="command-item"][3]',
    )  # [Frontend Developer]
    ROLE_BACKEND_DEVELOPER = (
        By.XPATH,
        '//div[@data-slot="command-item"][4]',
    )  # [Backend Developer]

    # [Start Interview with Copilot]
    START_INTERVIEW_WITH_COPILOT = (
        By.XPATH,
        '// button[text() = "Start Interview with Copilot"]',
    )

    # TODO: 选择不同的settings
    SELECT_YOUR_RESUME = (
        By.XPATH,
        '//button[contains(.,"Select your resume")]',
    )  # [Select your resume]

    # TODO: 下拉框没法看定位，抽空研究一下，现在模糊定位
    ETHAN_CARTER = (By.XPATH, '//*[normalize-space(text())="Ethan Carter.pdf"]')
    SELECT_YOUR_ROLE = (
        By.XPATH,
        '//button[contains(.,"Select your Role")]',
    )  # [Select your Role]

    # Software Engineer @ Meta
    SOFTWARE_ENGINEER = (
        By.XPATH,
        '//*[normalize-space(text())="Software Engineer @ Meta"]',
    )
    SOFTWARE_DEVELOPER = (
        By.XPATH,
        '//*[normalize-space(text())="Software Developer @ Google"]',
    )  # Software Developer @ Google
    FRONTEND_DEVELOPER = (
        By.XPATH,
        '//*[normalize-space(text())="Frontend Developer @ X"]',
    )  # Frontend Developer @ X

    LAUNCH = (By.XPATH, "//button[text() = 'Launch']")  # [Launch]

    # popup "Launch your Interview Copilot"
    LIVE_POPUP_TITLE = (By.XPATH, '//h2[text()="Launch your Interview Copilot"]')
    CONTINUE_IN_BROWSER = (
        By.XPATH,
        '//span[text()="Continue in browser"]',
    )  # [Continue in browser]

    SELECT_MEETING_ROOM = (By.XPATH, '//span[text()="Select"]')  # [Select]

    LEAVE_BUTTON = (By.XPATH, '//button[contains(., "Leave")]')  # [Leave]
    LEAVE = (
        By.XPATH,
        '//div[@data-slot="dropdown-menu-radio-group"]/div[1]',
    )  # [Leave]
    END = (By.XPATH, '//div[@data-slot="dropdown-menu-radio-group"]/div[2]')  # [End]

    YES_END_IT = (By.XPATH, '//button[text()="Yes, End it"]')  # [Yes, End it]
    NO_CONTINUE_THIS_SESSION = (
        By.XPATH,
        '//button[text()="No, Continue this session"]',
    )  # No, Continue this session

    # AI内容
    SECTION_TEXTS = (By.CSS_SELECTOR, ".ai-markdown-text p")
    
    # 问题时间戳
    QUESTION_TIMESTAMP = (By.CSS_SELECTOR, ".overflow-y-auto .rounded-md .h-9")
    
    # AI 回答时间戳
    ANWSER_TIMESTAMP = (By.CSS_SELECTOR, ".box-code-behind .text-xs span")

    # feedback title
    FEEDBACK_TITLE = (
        By.XPATH,
        '//div[text()="Well done! You finished your interview with our AI Copilot!"]',
    )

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

    def click_my_role(self):
        """点击主页 [My Role Is] 下拉框"""
        my_role_is = self.wait_for_element_clickable(self.MY_ROLE_IS)
        my_role_is.click()
        return self

    def choose_my_role_software_developer(self):
        """设置外层角色为 [Software Developer]"""
        self.click_my_role()
        software_developer = self.wait_for_element_clickable(
            self.ROLE_SOFTWARE_DEVELOPER
        )
        software_developer.click()
        return self

    def choose_my_role_frontend_developer(self):
        """设置外层角色为 [Frontend Developer]"""
        self.click_my_role()
        frontend_developer = self.wait_for_element_clickable(
            self.ROLE_FRONTEND_DEVELOPER
        )
        frontend_developer.click()
        return self

    # 页面特定方法 start general interview
    def start_general_interview(self):
        """start general interview"""
        # TODO：这里没找到，可以先默认
        # start_general_interview_option = self.wait_for_element_visible(self.GENERAL_INTERVIEW)
        # start_general_interview_option.click()  # 点击 [General Interview]
        start_interview = self.wait_for_element_visible(
            self.START_INTERVIEW_WITH_COPILOT
        )
        # 使用JavaScript执行点击，避免元素被拦截
        self.driver.execute_script("arguments[0].click();", start_interview)
        return self

    def launch_new_interview(self):
        """点击 [Launch] Button"""
        launch_button = self.wait_for_element_clickable(self.LAUNCH)
        launch_button.click()
        return self

    def launch_interview_by_default(self):
        """使用默认settings，Launch Interview"""
        self.start_general_interview()
        self.launch_new_interview()
        return self

    def select_ethan_carter_resume(self):
        """选择 [Ethan Carter.pdf] 选项"""
        select_your_resume = self.wait_for_element_clickable(self.SELECT_YOUR_RESUME)
        select_your_resume.click()
        ethan_carter_resume = self.wait_for_element_clickable(self.ETHAN_CARTER)
        ethan_carter_resume.click()
        return self

    def select_your_role(self):
        """点击 [Select your Role] 下拉框"""
        select_your_role = self.wait_for_element_clickable(self.SELECT_YOUR_ROLE)
        select_your_role.click()
        return self

    def launch_interview_for_software_engineer(self):
        """选择 [Software engineer] Role"""
        self.select_your_role()
        software_engineer = self.wait_for_element_clickable(self.SOFTWARE_ENGINEER)
        software_engineer.click()
        self.driver.save_screenshot("screenshot.png")
        self.launch_new_interview()
        return self

    def launch_interview_for_software_developer(self):
        """选择 [Software Developer] Role"""
        self.select_your_role()
        software_engineer = self.wait_for_element_clickable(self.SOFTWARE_DEVELOPER)
        software_engineer.click()
        self.driver.save_screenshot("screenshot.png")
        self.launch_new_interview()
        return self

    def launch_interview_for_frontend_developer(self):
        """选择 [Frontend Developer] Role"""
        self.select_your_role()
        frontend_engineer = self.wait_for_element_clickable(self.FRONTEND_DEVELOPER)
        frontend_engineer.click()
        self.launch_new_interview()
        return self

    def launch_interview_by_other_settings(self):
        # todo
        pass

    def is_launch_interview_successful(self):
        current_url = self.driver.current_url
        if "/session/live/" not in current_url:
            return False
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.LIVE_POPUP_TITLE)
            )
            return True
        except TimeoutException:
            return False

    def continue_in_browser(self):
        """开启General Interview的弹窗处理"""
        continue_in_browser = self.wait_for_element_clickable(self.CONTINUE_IN_BROWSER)
        continue_in_browser.click()
        return self

    def open_new_tab(self, url, switch_back=True):
        """开启一个新 tab，打开测试视频"""
        original_window = self.driver.current_window_handle

        # 用 Selenium 4 原生 API 打开新 tab
        self.driver.switch_to.new_window("tab")
        self.driver.get(url)

        new_window = self.driver.current_window_handle

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "html"))
        )

        if switch_back:
            self.driver.switch_to.window(original_window)
            return self
        else:
            return new_window

    def select_share_screen(self, url):
        """选择特定screen，监听当前测试screen"""
        self.open_new_tab(url, True)
        time.sleep(10)
        select_button = self.wait_for_element_clickable(self.SELECT_MEETING_ROOM)
        select_button.click()
        time.sleep(10)
        return self

    def get_ai_content(self):
        """获取ai内容"""
        # todo：断言和持久化
        time.sleep(60)
        section_texts = self.driver.find_elements(*self.SECTION_TEXTS)

        # 确保data目录存在
        data_dir = Path("data")
        data_dir.mkdir(exist_ok=True)

        # 生成带时间戳的文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"ai_content_{timestamp}.txt"
        file_path = data_dir / filename

        # 保存AI内容到文件
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(
                f"AI面试内容 - 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            )
            f.write("=" * 50 + "\n\n")
            for i, section_text in enumerate(section_texts, 1):
                f.write(f"第{i}段内容:\n")
                f.write(f"{section_text.text}\n")
                f.write("-" * 30 + "\n\n")

        # question_timestamps = self.driver.find_elements(*self.QUESTION_TIMESTAMP)
        # anwser_timestamps = self.driver.find_elements(*self.ANWSER_TIMESTAMP)
        # question_timestamps = [i.text for i in question_timestamps]
        # # dual mode 右侧也会拿到，所以截断成两个
        # anwser_timestamps = [i.text for i in anwser_timestamps[:2]]
        
        # first_q_cost, second_q_cost = self.calculate_timestamp_differences(question_timestamps, anwser_timestamps)
        
        # print('t'*60, first_q_cost, second_q_cost)
        # print(f"✅ AI内容已保存到: {file_path}")
        # return first_q_cost, second_q_cost

    def calculate_timestamp_differences(self, question_timestamps, answer_timestamps):
        """Return per-index differences between question and answer timestamps."""
        if len(question_timestamps) != len(answer_timestamps):
            raise ValueError("Timestamp lists must have the same length.")

        def to_seconds(timestamp):
            total = 0
            for part in timestamp.strip().split(":"):
                total = total * 60 + int(part)
            return total

        differences = []
        append = differences.append
        for question_time, answer_time in zip(question_timestamps, answer_timestamps):
            delta_seconds = to_seconds(answer_time) - to_seconds(question_time)
            if delta_seconds < 0:
                raise ValueError("Answer timestamp precedes question timestamp.")
            minutes, seconds = divmod(delta_seconds, 60)
            append(f"{minutes}:{seconds:02d}")

        return differences

    def end_session(self):
        """结束当前面试session"""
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
