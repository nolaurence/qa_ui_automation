import pytest
import logging
import allure

# 获取测试用例的日志记录器
logger = logging.getLogger(__name__)


@allure.epic("AI面试系统")
@allure.feature("Mock Interview")
@allure.story("Elon Musk 面试官")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    """
测试 Elon Musk 作为面试官的 mock interview 流程：
1. 用户登录
2. 访问 AI mock interview 页面
3. 选择 Elon Musk 作为面试官
4. 启动 mock interview
5. 验证面试启动状态
6. 结束 mock interview
7. 验证面试结束状态
"""
)
def test_mock_interview_with_musk(
    driver,
    base_url,
    login_page,
    mock_interview_page,
    login_credentials,
):
    """测试 mock interview，Musk 默认配置"""
    with allure.step("开始执行 mock interview with Musk 测试"):
        logger.info("🚀 开始执行 mock interview with Musk 测试")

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
            assert login_page.is_login_successful(), "登录失败"
            logger.info("✅ 登录验证成功")

        with allure.step("访问 AI mock interview 页面"):
            # 访问 mock interview 页面
            logger.info("🌐 访问 AI mock interview 页面...")
            driver.get("https://www.finalroundai.com/ai-mock-interview")
            logger.info("✅ 成功访问 AI mock interview 页面")

        with allure.step("选择 Elon Musk 作为面试官"):
            # 选择 Musk
            logger.info("👤 选择 Elon Musk 作为面试官...")
            mock_interview_page.choose_elon_musk()
            logger.info("✅ Elon Musk 选择成功")

        with allure.step("启动 mock interview"):
            # 不设置，用 default settings
            logger.info("🚀 启动 mock interview...")
            mock_interview_page.launch_mock_interview()
            logger.info("✅ Mock interview 启动成功")

        with allure.step("验证 mock interview 启动状态"):
            # 断言是否 launch 成功
            logger.info("✅ 验证 mock interview 启动状态...")
            assert mock_interview_page.check_for_mock_interview(), "Mock Interview 失败"
            logger.info("✅ Mock interview 启动状态验证成功")

        with allure.step("结束 mock interview"):
            # 结束 Mock Interview
            logger.info("🔚 结束 mock interview...")
            mock_interview_page.end_mock_interview()
            logger.info("✅ Mock interview 结束成功")

        with allure.step("验证 mock interview 结束状态"):
            # 断言是否结束
            logger.info("✅ 验证 mock interview 结束状态...")
            assert mock_interview_page.check_end_session()
            logger.info("✅ Mock interview 结束状态验证成功")

            logger.info("🎉 Mock interview with Musk 测试全部通过！")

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
