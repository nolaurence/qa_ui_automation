# 环境变量配置说明

本项目使用环境变量来配置自动化测试的各种参数。请根据你的需求创建 `.env` 文件。

## 必需的环境变量

### 浏览器配置
```bash
# 浏览器类型: chrome 或 firefox
BROWSER=chrome

# 是否使用无头模式: true 或 false  
HEADLESS=false
```

## 可选的环境变量

### 登录凭据
```bash
# 如果设置了这些变量，测试将包含登录相关功能
# 如果不设置，登录相关测试将被跳过
LOGIN_EMAIL=your_email@example.com
LOGIN_PASSWORD=your_password
```

### 音频文件配置
```bash
# 自定义音频文件路径，用于屏幕共享测试
# 如果不设置，将使用默认路径: resources/audio/{role}.mp3
SCREEN_SHARE_AUDIO=/path/to/your/audio/file.mp3
```

## 创建 .env 文件

1. 在项目根目录创建 `.env` 文件：
```bash
touch .env
```

2. 添加你需要的环境变量：
```bash
# 基本配置
BROWSER=chrome
HEADLESS=false

# 登录凭据（如果需要测试登录功能）
LOGIN_EMAIL=your_email@example.com
LOGIN_PASSWORD=your_password

# 音频文件（如果需要自定义）
# SCREEN_SHARE_AUDIO=/path/to/your/audio/file.mp3
```

## 环境变量说明

| 变量名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `BROWSER` | string | `chrome` | 浏览器类型，支持 `chrome` 或 `firefox` |
| `HEADLESS` | boolean | `false` | 是否使用无头模式运行浏览器 |
| `LOGIN_EMAIL` | string | - | 登录邮箱（可选，不设置则跳过登录测试） |
| `LOGIN_PASSWORD` | string | - | 登录密码（可选，不设置则跳过登录测试） |
| `SCREEN_SHARE_AUDIO` | string | - | 自定义音频文件路径（可选） |

## 使用示例

### 开发环境配置
```bash
BROWSER=chrome
HEADLESS=false
LOGIN_EMAIL=dev@example.com
LOGIN_PASSWORD=dev_password
```

### 生产环境配置
```bash
BROWSER=chrome
HEADLESS=true
LOGIN_EMAIL=prod@example.com
LOGIN_PASSWORD=prod_password
```

### 仅测试非登录功能
```bash
BROWSER=chrome
HEADLESS=false
# 不设置 LOGIN_EMAIL 和 LOGIN_PASSWORD
```

## 注意事项

1. `.env` 文件已被 `.gitignore` 忽略，不会提交到版本控制
2. 请确保不要将真实的登录凭据提交到代码仓库
3. 如果不设置登录凭据，登录相关的测试将被自动跳过
4. 音频文件路径如果不设置，将使用默认的 `resources/audio/{role}.mp3` 路径

