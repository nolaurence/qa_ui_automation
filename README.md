# AI面试系统自动化测试

一个基于Selenium的AI面试系统自动化测试框架，支持多种面试类型和角色配置。

## 🚀 功能特性

- **多种面试类型支持**
  - General Interview（通用面试）
  - Mock Interview（模拟面试）
  - 支持多种角色：Software Engineer、Software Developer、Frontend Developer

- **自动化测试流程**
  - 自动登录系统
  - 自动创建面试会话
  - 自动选择角色和简历
  - 自动启动面试流程
  - 自动获取AI内容

- **测试报告生成**
  - 集成Allure测试报告
  - 详细的测试执行日志
  - 可视化测试结果展示

- **文本相似度分析**
  - 原始文本与ASR识别文本的相似度计算
  - 多种相似度算法支持
  - 详细的差异分析报告

## 📁 项目结构

```
FianlRoundAIUIAuto/
├── pages/                 # 页面对象模型
│   ├── login.py          # 登录页面
│   ├── interview_copilot.py  # 面试助手页面
│   └── mock_interview.py     # 模拟面试页面
├── tests/                # 测试用例
│   ├── test_login.py     # 登录测试
│   ├── test_general_interview.py  # 通用面试测试
│   └── test_mock_interview.py     # 模拟面试测试
├── resources/            # 资源文件
│   ├── questions/        # 面试问题文本
│   ├── asr/             # ASR识别文本
│   └── audio/           # 音频文件
├── scripts/              # 工具脚本
│   ├── calculate_similarity.py  # 文本相似度计算
│   └── generate_audio.py       # 音频生成
├── data/                 # 数据文件（自动生成）
├── allure-results/       # Allure测试结果
├── allure-report/        # Allure测试报告
└── requirements.txt      # 项目依赖
```

## 🛠️ 安装要求

- Python 3.8+
- Chrome浏览器
- ChromeDriver

## 📦 安装步骤

1. **克隆项目**
```bash
git clone <your-repo-url>
cd FianlRoundAIUIAuto
```

2. **创建虚拟环境**
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **安装Allure（可选）**
```bash
# macOS
brew install allure

# Windows
scoop install allure

# Linux
wget -qO- https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.24.1/allure-commandline-2.24.1.tgz | tar -xz -C /opt/
export PATH="/opt/allure-2.24.1/bin:$PATH"
```

## 🚀 使用方法

### 1. 运行测试

**使用Allure报告**
```bash
python3 -m run_tests_with_allure
```

**直接运行pytest**
```bash
pytest tests/ -v
```

### 2. 文本相似度分析

```bash
python3 scripts/calculate_similarity.py
```

### 3. 查看测试报告

```bash
allure open allure-report
```

## ⚙️ 配置说明

### 环境变量

创建 `.env` 文件（已加入.gitignore）：
```env
EMAIL=your-email@example.com
PASSWORD=your-password
BASE_URL=https://www.finalroundai.com
```

### 测试配置

在 `pytest.ini` 中配置测试参数：
```ini
[tool:pytest]
addopts = -v --tb=short
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

## 📊 测试报告

项目集成了Allure测试报告，提供：
- 测试执行时间线
- 测试步骤详情
- 失败原因分析
- 测试覆盖率统计
- 可视化图表展示

## 🔧 开发指南

### 添加新的测试用例

1. 在 `tests/` 目录下创建新的测试文件
2. 继承现有的测试基类
3. 使用页面对象模型进行元素操作
4. 添加适当的断言和验证

### 页面对象模型

每个页面都有对应的类，包含：
- 元素定位器
- 页面操作方法
- 等待和验证逻辑

## 🐛 常见问题

### ChromeDriver版本不匹配
确保ChromeDriver版本与Chrome浏览器版本兼容。

### 元素定位失败
检查页面元素是否发生变化，更新相应的定位器。

### 测试超时
适当调整等待时间，或检查网络连接状态。

## 📝 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🤝 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件
- 参与讨论

---

**注意**: 请确保在运行测试前配置正确的环境变量和凭据信息。
