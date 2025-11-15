import io
import os
import sys
import time
import logging
import pytest
from pathlib import Path
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from pages.login import LoginPage
from pages.interview_copilot import InterviewCopilot
from pages.mock_interview import MockInterview
import os as _os
import time as _time
import tempfile as _tempfile
import datetime as _dt

# cspell:ignore prefs

"""
平台自适应配置说明：

1. macOS (开发环境):
   - 使用默认 Chrome 配置
   - 支持有头/无头模式
   - 便于本地调试

2. Linux (服务器环境):
   - 强制启用 --no-sandbox, --disable-dev-shm-usage
   - 每次会话使用独立用户数据目录
   - ChromeDriver 日志落盘
   - 推荐使用 headless 模式

3. 环境变量控制:
   - BROWSER: chrome/firefox
   - HEADLESS: true/false
   - 可通过 .env 文件或命令行设置
"""

# Windows 控制台默认不支持 Emoji，主动切换到 UTF-8，避免 charmap 编码错误
def _ensure_utf8_console():
    if os.name != "nt":
        return

    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if stream is None:
            continue
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
            continue
        except AttributeError:
            pass
        buffer = getattr(stream, "buffer", None)
        if buffer is None:
            continue
        try:
            wrapper = io.TextIOWrapper(buffer, encoding="utf-8", errors="replace")
        except Exception:
            continue
        setattr(sys, stream_name, wrapper)


_ensure_utf8_console()

# 配置详细日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("test_execution.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)

# 加载 .env（若存在）
load_dotenv()

# 检测操作系统
IS_LINUX = _os.name == "posix" and not _os.path.exists("/usr/bin/sw_vers")
IS_MACOS = _os.name == "posix" and _os.path.exists("/usr/bin/sw_vers")

# 配置信息
BASE_URL = "https://www.finalroundai.com/"
BROWSER_TYPE = os.environ.get("BROWSER", "chrome").lower()
HEADLESS = os.environ.get("HEADLESS", "false").lower() == "true"


def get_browser_instance(browser_type, headless=False, role="software_engineer"):
    """根据指定的浏览器类型创建WebDriver实例"""
    if browser_type == "chrome":
        options = ChromeOptions()

        # 平台特定的配置
        if IS_MACOS:
            # macOS 开发环境配置
            if headless:
                options.add_argument("--headless")
            else:
                options.add_argument("--start-maximized")

            # macOS 可选优化参数
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")

            # macOS 通常不需要 --no-sandbox
            # 使用默认用户数据目录，便于调试
        else:
            # 其他平台（Windows 等）
            if headless:
                options.add_argument("--headless")
            else:
                options.add_argument("--start-maximized")

        # 通用配置（所有平台）
        # 启用浏览器 console 日志
        try:
            options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
        except Exception:
            pass

        # 通过注入的方式，默认选择窗口
        options.add_argument(f"--auto-select-desktop-capture-source={role}.mp3")
        options.add_argument("--use-fake-device-for-media-stream")

        # 更精确的方式：预设通知权限为拒绝
        prefs = {
            "profile.default_content_setting_values.notifications": 1,  # 1=允许, 2=禁止
            "profile.default_content_setting_values.media_stream_mic": 1,
            "profile.default_content_setting_values.media_stream_camera": 1,
        }
        options.add_experimental_option("prefs", prefs)

        return webdriver.Chrome(options=options)


@pytest.fixture(scope="function")
def role_config(request):
    """返回角色配置，支持通过参数化传递"""
    # 如果没有参数化，使用默认值
    return getattr(request, "param", "software_engineer")


@pytest.fixture(scope="function")
def driver(role_config):
    """初始化并返回WebDriver实例，测试结束后自动关闭"""
    logger.info(f"🔧 开始初始化 WebDriver, role={role_config}")

    # 初始化浏览器
    logger.info(f"🌐 创建浏览器实例: {BROWSER_TYPE}, headless={HEADLESS}")
    try:
        browser = get_browser_instance(BROWSER_TYPE, HEADLESS, role_config)
        logger.info("✅ 浏览器实例创建成功")
    except Exception as e:
        logger.error(f"❌ 浏览器实例创建失败: {e}")
        raise

    # browser.maximize_window()
    logger.info("⏱️ 设置隐式等待时间: 20秒")
    browser.implicitly_wait(20)
    logger.info("✅ 隐式等待时间设置完成")

    # 返回driver实例给测试用例使用
    logger.info("🚀 准备返回浏览器实例给测试用例...")
    yield browser

    # 若用例失败则抓取浏览器console日志
    logger.info("📝 开始收集浏览器日志...")
    try:
        logs = browser.get_log("browser")
        if logs:
            artifacts = Path("artifacts")
            artifacts.mkdir(exist_ok=True)
            ts = _time.strftime("%Y%m%d_%H%M%S")
            log_file = artifacts / f"browser_console_{ts}.log"
            (log_file).write_text(
                "\n".join(f"[{x.get('level')}] {x.get('message')}" for x in logs),
                encoding="utf-8",
            )
            logger.info(f"✅ 浏览器 console 日志已保存到: {log_file}")
        else:
            logger.info("ℹ️ 没有浏览器 console 日志需要保存")
    except Exception as e:
        logger.warning(f"⚠️ 保存浏览器 console 日志失败: {e}")

    # 测试结束后执行清理操作
    logger.info("🧹 开始清理浏览器资源...")
    time.sleep(5)  # 给页面一些时间完成最终操作
    logger.info("⏰ 等待 5 秒完成最终操作...")

    try:
        browser.quit()
        logger.info("✅ 浏览器已成功关闭")
    except Exception as e:
        logger.error(f"❌ 关闭浏览器时出错: {e}")

    logger.info("🏁 WebDriver fixture 清理完成")


@pytest.fixture(scope="function")
def base_url():
    """返回应用的基础URL"""
    return BASE_URL


@pytest.fixture(scope="function")
def login_page(driver):
    """返回login页面对象"""
    return LoginPage(driver)


@pytest.fixture(scope="function")
def interview_copilot_page(driver):
    """返回 interview copilot 页面对象"""
    return InterviewCopilot(driver)


@pytest.fixture(scope="function")
def mock_interview_page(driver):
    """返回 mock interview 页面对象"""
    return MockInterview(driver)


@pytest.fixture(scope="function")
def screen_share_media_url(role_config):
    """返回用于共享屏幕/音频的本地音频文件URL，不存在则跳过测试。"""

    def _default_audio_path():
        # 从项目根目录的 resources/audio 目录读取
        project_root = Path(__file__).parent.parent
        return (project_root / "resources" / "audio" / "en" / f"{role_config}.mp3").resolve()

    # 支持通过环境变量指定音频文件路径
    audio_path = os.getenv("SCREEN_SHARE_AUDIO")
    if not audio_path:
        audio_path = str(_default_audio_path())

    if not Path(audio_path).is_file():
        pytest.skip(
            f"未找到测试音频文件: {audio_path}，请在 resources/audio/ 放置音频文件或设置环境变量 SCREEN_SHARE_AUDIO"
        )
    return f"file://{audio_path}"


@pytest.fixture(scope="function")
def login_credentials():
    """从环境变量读取登录凭据，缺失则跳过测试。"""
    email = os.getenv("LOGIN_EMAIL")
    password = os.getenv("LOGIN_PASSWORD")
    if not email or not password:
        pytest.skip("未设置 LOGIN_EMAIL/LOGIN_PASSWORD 环境变量，跳过登录相关用例。")
    return email, password
