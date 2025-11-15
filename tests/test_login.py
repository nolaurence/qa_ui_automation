import pytest
import time
import logging
import allure

# 获取测试用例的日志记录器
logger = logging.getLogger(__name__)


@allure.epic("用户认证系统")
@allure.feature("登录功能")
@allure.story("用户登录登出流程")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    """
测试用户登录和登出功能的完整流程：
1. 访问登录页面
2. 输入有效凭据进行登录
3. 验证登录成功状态
4. 执行登出操作
5. 验证登出成功状态
"""
)
def test_login_functionality(
    driver,
    base_url,
    login_page,
    login_credentials,
):
    """测试登录、登出功能"""
    with allure.step("开始执行登录功能测试"):
        logger.info("🚀 开始执行登录功能测试")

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

        with allure.step("执行登出操作"):
            # 执行登出操作
            logger.info("🚪 开始执行登出操作...")
            login_page.logout()
            logger.info("✅ 登出操作执行完成")

        with allure.step("验证登出结果"):
            # 验证登出结果
            logger.info("✅ 开始验证登出结果...")
            assert login_page.is_logout_successful(), "登出成功"
            logger.info("✅ 登出验证成功")

            logger.info("🎉 登录功能测试全部通过！")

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
