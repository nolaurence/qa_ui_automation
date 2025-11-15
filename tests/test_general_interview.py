import pytest
import logging
import allure

# 获取测试用例的日志记录器
logger = logging.getLogger(__name__)


@allure.epic("AI面试系统")
@allure.feature("General Interview")
@allure.story("默认配置面试流程")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    """
测试 general interview 的默认配置流程：
1. 用户登录
2. 访问 interview copilot 页面
3. 创建 general interview 会话
4. 使用默认设置启动面试
5. 在浏览器中继续面试
6. 选择共享屏幕音频
7. 获取AI内容
8. 结束面试会话
"""
)
def test_general_interview_by_default(
    driver,
    base_url,
    login_page,
    interview_copilot_page,
    screen_share_media_url,
    login_credentials,
):
    """测试general interview，默认角色、默认配置"""
    with allure.step("开始执行 general interview 默认配置测试"):
        logger.info("🚀 开始执行 general interview 默认配置测试")

    try:
        with allure.step("访问基础URL"):
            # 访问基础URL
            logger.info(f"🌐 访问基础URL: {base_url}")
            driver.get(base_url)
            logger.info("✅ 成功访问基础URL")

        with allure.step("执行登录操作"):
            # 执行登录操作（从环境变量注入的凭据）
            logger.info("🔐 开始执行登录操作...")
            email, password = login_credentials
            logger.info(f"📧 使用邮箱: {email}")
            login_page.login(email, password)
            logger.info("✅ 登录操作执行完成")

        with allure.step("验证登录结果"):
            # 验证登录结果
            logger.info("✅ 开始验证登录结果...")
            assert login_page.is_login_successful(), "登录成功"
            logger.info("✅ 登录验证成功")

        with allure.step("访问 interview copilot 页面"):
            # 访问 interview copilot 页面
            logger.info("🌐 访问 interview copilot 页面...")
            driver.get("https://www.finalroundai.com/interview-copilot")
            logger.info("✅ 成功访问 interview copilot 页面")

        with allure.step("创建 general interview 会话"):
            # 开始会话
            logger.info("🎬 开始创建 general interview 会话...")
            interview_copilot_page.start_general_interview()
            logger.info("✅ general interview 会话创建成功")

        with allure.step("使用默认设置启动面试"):
            # 不设置，用 default settings
            logger.info("⚙️ 使用默认设置启动面试...")
            interview_copilot_page.launch_interview_by_default()
            logger.info("✅ 默认设置面试启动成功")

        with allure.step("在浏览器中继续面试"):
            # 在浏览器继续
            logger.info("🌐 在浏览器中继续面试...")
            interview_copilot_page.continue_in_browser()
            logger.info("✅ 浏览器继续面试成功")

        with allure.step("选择共享屏幕音频"):
            # 选择 meeting tab（路径由 fixture 注入，根据角色自动选择对应音频）
            logger.info("🎵 选择共享屏幕音频...")
            interview_copilot_page.select_share_screen(screen_share_media_url)
            logger.info("✅ 共享屏幕音频选择成功")

        with allure.step("获取AI内容"):
            # 获取ai内容
            logger.info("🤖 获取AI内容...")
            interview_copilot_page.get_ai_content()
            logger.info("✅ AI内容获取成功")

        with allure.step("结束面试会话"):
            # 结束会话
            logger.info("🔚 结束面试会话...")
            interview_copilot_page.end_session()
            logger.info("✅ 面试会话结束成功")

        with allure.step("验证会话结束状态"):
            # 断言是否结束
            logger.info("✅ 验证会话结束状态...")
            assert interview_copilot_page.check_end_session()
            logger.info("✅ 会话结束状态验证成功")

            logger.info("🎉 general interview 默认配置测试全部通过！")

    except Exception as e:
        logger.error(f"❌ 测试执行过程中出现错误: {e}")
        allure.attach(
            f"测试失败详情: {str(e)}", "错误信息", allure.attachment_type.TEXT
        )
        allure.attach(
            f"页面标题: {driver.title}\n页面URL: {driver.current_url}",
            "页面状态",
            allure.attachment_type.TEXT,
        )
        raise


@allure.epic("AI面试系统")
@allure.feature("General Interview")
@allure.story("Software Engineer 角色面试")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    """
测试 software engineer 角色的 general interview 流程：
1. 用户登录
2. 访问 interview copilot 页面
3. 创建 general interview 会话
4. 选择 Zack 简历
5. 启动 software engineer 面试
6. 在浏览器中继续面试
7. 选择共享屏幕音频
8. 获取AI内容
9. 结束面试会话
"""
)
@pytest.mark.parametrize("role_config", ["software_engineer"], indirect=True)
def test_general_interview_for_software_engineer(
    driver,
    base_url,
    login_page,
    interview_copilot_page,
    screen_share_media_url,
    login_credentials,
):
    """测试general interview，software engineer"""
    with allure.step("开始执行 software engineer 角色测试"):
        logger.info("🚀 开始执行 software engineer 角色测试")

    try:
        with allure.step("访问基础URL"):
            # 访问基础URL
            logger.info(f"🌐 访问基础URL: {base_url}")
            driver.get(base_url)
            logger.info("✅ 成功访问基础URL")

        with allure.step("执行登录操作"):
            # 执行登录操作（从环境变量注入的凭据）
            logger.info("🔐 开始执行登录操作...")
            email, password = login_credentials
            logger.info(f"📧 使用邮箱: {email}")
            login_page.login(email, password)
            logger.info("✅ 登录操作执行完成")

        with allure.step("验证登录结果"):
            # 验证登录结果
            logger.info("✅ 开始验证登录结果...")
            assert login_page.is_login_successful(), "登录成功"
            logger.info("✅ 登录验证成功")

        with allure.step("访问 interview copilot 页面"):
            # 访问 interview copilot 页面
            logger.info("🌐 访问 interview copilot 页面...")
            driver.get("https://www.finalroundai.com/interview-copilot")
            logger.info("✅ 成功访问 interview copilot 页面")

        with allure.step("选择 software engineer 角色"):
            # 选择角色
            logger.info("👤 开始选择 software engineer 角色...")

        with allure.step("创建 general interview 会话"):
            # 开始会话
            logger.info("🎬 开始创建 general interview 会话...")
            interview_copilot_page.start_general_interview()
            logger.info("✅ general interview 会话创建成功")

        with allure.step("选择 Ethan Carter 简历"):
            # software engineer
            logger.info("📄 选择 Ethan Carter 简历...")
            interview_copilot_page.select_ethan_carter_resume()
            logger.info("✅ Ethan Carter 简历选择成功")

        with allure.step("启动 software engineer 面试"):
            logger.info("🚀 启动 software engineer 面试...")
            interview_copilot_page.launch_interview_for_software_engineer()
            logger.info("✅ software engineer 面试启动成功")

        with allure.step("在浏览器中继续面试"):
            # # 在浏览器继续
            logger.info("🌐 在浏览器中继续面试...")
            interview_copilot_page.continue_in_browser()
            logger.info("✅ 浏览器继续面试成功")

        with allure.step("选择共享屏幕音频"):
            # 选择 meeting tab（路径由 fixture 注入，根据角色自动选择对应音频）
            logger.info("🎵 选择共享屏幕音频...")
            interview_copilot_page.select_share_screen(screen_share_media_url)
            logger.info("✅ 共享屏幕音频选择成功")

        with allure.step("获取AI内容"):
            # 获取ai内容
            logger.info("🤖 获取AI内容...")
            interview_copilot_page.get_ai_content()
            logger.info("✅ AI内容获取成功")

        with allure.step("结束面试会话"):
            # 结束会话
            logger.info("🔚 结束面试会话...")
            interview_copilot_page.end_session()
            logger.info("✅ 面试会话结束成功")

        with allure.step("验证会话结束状态"):
            # 断言是否结束
            logger.info("✅ 验证会话结束状态...")
            assert interview_copilot_page.check_end_session()
            logger.info("✅ 会话结束状态验证成功")

            logger.info("🎉 software engineer 角色测试全部通过！")

    except Exception as e:
        logger.error(f"❌ 测试执行过程中出现错误: {e}")
        allure.attach(
            f"测试失败详情: {str(e)}", "错误信息", allure.attachment_type.TEXT
        )
        allure.attach(
            f"页面标题: {driver.title}\n页面URL: {driver.current_url}",
            "页面状态",
            allure.attachment_type.TEXT,
        )
        raise


@allure.epic("AI面试系统")
@allure.feature("General Interview")
@allure.story("Software Developer 角色面试")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    """
测试 software developer 角色的 general interview 流程：
1. 用户登录
2. 访问 interview copilot 页面
3. 选择 software developer 角色
4. 创建 general interview 会话
5. 选择 Zack 简历
6. 启动 software developer 面试
7. 在浏览器中继续面试
8. 选择共享屏幕音频
9. 获取AI内容
10. 结束面试会话
"""
)
@pytest.mark.parametrize("role_config", ["software_developer"], indirect=True)
def test_general_interview_for_software_developer(
    driver,
    base_url,
    login_page,
    interview_copilot_page,
    screen_share_media_url,
    login_credentials,
):
    """测试general interview，software developer"""
    with allure.step("开始执行 software developer 角色测试"):
        logger.info("🚀 开始执行 software developer 角色测试")

    try:
        with allure.step("访问基础URL"):
            # 访问基础URL
            logger.info(f"🌐 访问基础URL: {base_url}")
            driver.get(base_url)
            logger.info("✅ 成功访问基础URL")

        with allure.step("执行登录操作"):
            # 执行登录操作（从环境变量注入的凭据）
            logger.info("🔐 开始执行登录操作...")
            email, password = login_credentials
            logger.info(f"📧 使用邮箱: {email}")
            login_page.login(email, password)
            logger.info("✅ 登录操作执行完成")

        with allure.step("验证登录结果"):
            # 验证登录结果
            logger.info("✅ 开始验证登录结果...")
            assert login_page.is_login_successful(), "登录成功"
            logger.info("✅ 登录验证成功")

        with allure.step("访问 interview copilot 页面"):
            # 访问 interview copilot 页面
            logger.info("🌐 访问 interview copilot 页面...")
            driver.get("https://www.finalroundai.com/interview-copilot")
            logger.info("✅ 成功访问 interview copilot 页面")

        with allure.step("选择 software developer 角色"):
            # 选择外层角色
            logger.info("👤 选择 software developer 角色...")
            interview_copilot_page.choose_my_role_software_developer()
            logger.info("✅ software developer 角色选择成功")

        with allure.step("创建 general interview 会话"):
            # 开始会话
            logger.info("🎬 开始创建 general interview 会话...")
            interview_copilot_page.start_general_interview()
            logger.info("✅ general interview 会话创建成功")

        with allure.step("选择 Ethan Carter 简历"):
            # software developer
            logger.info("📄 选择 Ethan Carter 简历...")
            interview_copilot_page.select_ethan_carter_resume()
            logger.info("✅ Ethan Carter 简历选择成功")

        with allure.step("启动 software developer 面试"):
            logger.info("🚀 启动 software developer 面试...")
            interview_copilot_page.launch_interview_for_software_developer()
            logger.info("✅ software developer 面试启动成功")

        with allure.step("在浏览器中继续面试"):
            # # 在浏览器继续
            logger.info("🌐 在浏览器中继续面试...")
            interview_copilot_page.continue_in_browser()
            logger.info("✅ 浏览器继续面试成功")

        with allure.step("选择共享屏幕音频"):
            # 选择 meeting tab（路径由 fixture 注入，根据角色自动选择对应音频）
            logger.info("🎵 选择共享屏幕音频...")
            interview_copilot_page.select_share_screen(screen_share_media_url)
            logger.info("✅ 共享屏幕音频选择成功")

        with allure.step("获取AI内容"):
            # 获取ai内容
            logger.info("🤖 获取AI内容...")
            interview_copilot_page.get_ai_content()
            logger.info("✅ AI内容获取成功")

        with allure.step("结束面试会话"):
            # 结束会话
            logger.info("🔚 结束面试会话...")
            interview_copilot_page.end_session()
            logger.info("✅ 面试会话结束成功")

        with allure.step("验证会话结束状态"):
            # 断言是否结束
            logger.info("✅ 验证会话结束状态...")
            assert interview_copilot_page.check_end_session()
            logger.info("✅ 会话结束状态验证成功")

            logger.info("🎉 software developer 角色测试全部通过！")

    except Exception as e:
        logger.error(f"❌ 测试执行过程中出现错误: {e}")
        allure.attach(
            f"测试失败详情: {str(e)}", "错误信息", allure.attachment_type.TEXT
        )
        allure.attach(
            f"页面标题: {driver.title}\n页面URL: {driver.current_url}",
            "页面状态",
            allure.attachment_type.TEXT,
        )
        raise


@allure.epic("AI面试系统")
@allure.feature("General Interview")
@allure.story("Frontend Developer 角色面试")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    """
测试 frontend developer 角色的 general interview 流程：
1. 用户登录
2. 访问 interview copilot 页面
3. 选择 frontend developer 角色
4. 创建 general interview 会话
5. 选择 Zack 简历
6. 启动 frontend developer 面试
7. 在浏览器中继续面试
8. 选择共享屏幕音频
9. 获取AI内容
10. 结束面试会话
"""
)
@pytest.mark.parametrize("role_config", ["frontend_developer"], indirect=True)
def test_general_interview_for_frontend_developer(
    driver,
    base_url,
    login_page,
    interview_copilot_page,
    screen_share_media_url,
    login_credentials,
):
    """测试general interview，frontend developer"""
    with allure.step("开始执行 frontend developer 角色测试"):
        logger.info("🚀 开始执行 frontend developer 角色测试")

    try:
        with allure.step("访问基础URL"):
            # 访问基础URL
            logger.info(f"🌐 访问基础URL: {base_url}")
            driver.get(base_url)
            logger.info("✅ 成功访问基础URL")

        with allure.step("执行登录操作"):
            # 执行登录操作（从环境变量注入的凭据）
            logger.info("🔐 开始执行登录操作...")
            email, password = login_credentials
            logger.info(f"📧 使用邮箱: {email}")
            login_page.login(email, password)
            logger.info("✅ 登录操作执行完成")

        with allure.step("验证登录结果"):
            # 验证登录结果
            logger.info("✅ 开始验证登录结果...")
            assert login_page.is_login_successful(), "登录成功"
            logger.info("✅ 登录验证成功")

        with allure.step("访问 interview copilot 页面"):
            # 访问 interview copilot 页面
            logger.info("🌐 访问 interview copilot 页面...")
            driver.get("https://www.finalroundai.com/interview-copilot")
            logger.info("✅ 成功访问 interview copilot 页面")

        with allure.step("选择 frontend developer 角色"):
            # 选择外层角色
            logger.info("👤 选择 frontend developer 角色...")
            interview_copilot_page.choose_my_role_frontend_developer()
            logger.info("✅ frontend developer 角色选择成功")

        with allure.step("创建 general interview 会话"):
            # 开始会话
            logger.info("🎬 开始创建 general interview 会话...")
            interview_copilot_page.start_general_interview()
            logger.info("✅ general interview 会话创建成功")

        with allure.step("选择 Ethan Carter 简历"):
            # frontend developer
            logger.info("📄 选择 Ethan Carter 简历...")
            interview_copilot_page.select_ethan_carter_resume()
            logger.info("✅ Ethan Carter 简历选择成功")

        with allure.step("启动 frontend developer 面试"):
            logger.info("🚀 启动 frontend developer 面试...")
            interview_copilot_page.launch_interview_for_frontend_developer()
            logger.info("✅ frontend developer 面试启动成功")

        with allure.step("在浏览器中继续面试"):
            # 在浏览器继续
            logger.info("🌐 在浏览器中继续面试...")
            interview_copilot_page.continue_in_browser()
            logger.info("✅ 浏览器继续面试成功")

        with allure.step("选择共享屏幕音频"):
            # 选择 meeting tab（路径由 fixture 注入，根据角色自动选择对应音频）
            logger.info("🎵 选择共享屏幕音频...")
            interview_copilot_page.select_share_screen(screen_share_media_url)
            logger.info("✅ 共享屏幕音频选择成功")

        with allure.step("获取AI内容"):
            # 获取ai内容
            logger.info("🤖 获取AI内容...")
            interview_copilot_page.get_ai_content()
            logger.info("✅ AI内容获取成功")

        with allure.step("结束面试会话"):
            # 结束会话
            logger.info("🔚 结束面试会话...")
            interview_copilot_page.end_session()
            logger.info("✅ 面试会话结束成功")

        with allure.step("验证会话结束状态"):
            # 断言是否结束
            logger.info("✅ 验证会话结束状态...")
            assert interview_copilot_page.check_end_session()
            logger.info("✅ 会话结束状态验证成功")

            logger.info("🎉 frontend developer 角色测试全部通过！")

    except Exception as e:
        logger.error(f"❌ 测试执行过程中出现错误: {e}")
        allure.attach(
            f"测试失败详情: {str(e)}", "错误信息", allure.attachment_type.TEXT
        )
        allure.attach(
            f"页面标题: {driver.title}\n页面URL: {driver.current_url}",
            "页面状态",
            allure.attachment_type.TEXT,
        )
        raise


if __name__ == "__main__":
    pytest.main()
