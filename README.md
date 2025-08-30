# 网站内容收集器

**此项目由 Trae 开发**

一个基于Python的自动化网站内容收集工具，类似于RSS订阅，但支持使用浏览器登录并抓取需要认证的网站内容。

## 功能特点

- 🌐 **浏览器自动化**: 使用Selenium控制真实浏览器，支持JavaScript渲染
- 🔐 **自动登录**: 利用浏览器保存的登录信息，自动处理需要认证的网站
- ⏰ **定时收集**: 支持灵活的定时任务配置，自动定期收集内容
- 📊 **多格式存储**: 支持JSON、CSV、HTML多种格式保存数据
- 🎯 **智能解析**: 使用CSS选择器精确提取标题、内容、链接等信息
- 📱 **多网站支持**: 可同时配置和管理多个网站的内容收集
- 🔄 **滚动加载**: 支持无限滚动页面的内容加载
- 📝 **详情页抓取**: 可选择进入文章详情页获取完整内容

## 系统要求

- Windows 10/11
- Python 3.8+
- Chrome 或 Edge 浏览器

## 安装步骤

### 1. 安装Python依赖

```bash
pip install -r requirements.txt
```

### 2. 配置网站

编辑 `config/sites.yaml` 文件，添加要收集的网站配置：

```yaml
my_website:
  name: "我的网站"
  url: "https://example.com"
  enabled: true  # 启用此网站
  
  # 如果需要登录
  login_required: true
  login_url: "https://example.com/login"
  username_selector: "input[name='username']"
  password_selector: "input[name='password']"
  submit_selector: "button[type='submit']"
  
  # 内容抓取规则
  content_selectors:
    title: "h1, .title"
    content: ".content, .article-body"
    link: "a[href]"
    date: ".date, .publish-time"
```

### 3. 配置系统参数

编辑 `config/system.yaml` 文件，设置定时任务和浏览器参数：

```yaml
schedule:
  hour: "*/2"    # 每2小时执行一次
  minute: "0"
  second: "0"

browser:
  headless: false  # 显示浏览器窗口（调试时建议设为false）
  timeout: 30
```

## 使用方法

### 命令行操作

```bash
# 立即执行一次收集
python main.py run

# 启动定时任务（持续运行）
python main.py start

# 查看系统状态
python main.py status
```

### 首次使用建议

1. **设置浏览器登录信息**：
   - 手动打开浏览器，登录需要收集的网站
   - 确保浏览器保存了登录信息
   - 程序会自动使用这些保存的登录状态

2. **测试配置**：
   - 先设置 `headless: false` 观察浏览器操作
   - 使用 `python main.py run` 测试单次收集
   - 确认配置正确后再启动定时任务

3. **调整选择器**：
   - 使用浏览器开发者工具（F12）查看网页结构
   - 根据实际网页调整CSS选择器
   - 测试确保能正确提取内容

## 配置说明

### 网站配置 (sites.yaml)

| 参数 | 说明 | 示例 |
|------|------|------|
| `name` | 网站名称 | "我的博客" |
| `url` | 网站首页URL | "https://blog.example.com" |
| `enabled` | 是否启用收集 | `true` / `false` |
| `login_required` | 是否需要登录 | `true` / `false` |
| `login_url` | 登录页面URL | "https://example.com/login" |
| `username_selector` | 用户名输入框选择器 | "input[name='username']" |
| `password_selector` | 密码输入框选择器 | "input[name='password']" |
| `submit_selector` | 登录按钮选择器 | "button[type='submit']" |
| `content_selectors` | 内容提取选择器 | 见下表 |
| `scroll_to_load` | 是否滚动加载 | `true` / `false` |
| `max_scroll_times` | 最大滚动次数 | `3` |
| `extract_detail` | 是否抓取详情页 | `true` / `false` |

### 内容选择器 (content_selectors)

| 选择器 | 说明 | 示例 |
|--------|------|------|
| `title` | 标题选择器 | "h1, .title, .article-title" |
| `content` | 内容选择器 | ".content, .article-body" |
| `link` | 链接选择器 | "a[href]" |
| `date` | 日期选择器 | ".date, .publish-time" |

### 系统配置 (system.yaml)

| 参数 | 说明 | 示例 |
|------|------|------|
| `schedule.hour` | 执行小时 | "*/2" (每2小时), "9,12,15,18" (指定时间) |
| `schedule.minute` | 执行分钟 | "0" (整点), "*/30" (每30分钟) |
| `browser.headless` | 无头模式 | `true` (后台运行), `false` (显示窗口) |
| `browser.timeout` | 超时时间(秒) | `30` |
| `storage.data_dir` | 数据目录 | "data" |
| `storage.cleanup_days` | 清理天数 | `30` |

## 数据存储

收集的数据会保存在 `data` 目录下：

```
data/
├── json/          # JSON格式数据
├── csv/           # CSV格式数据
├── html/          # HTML格式报告
└── index.json     # 收集历史索引
```

### 数据格式

每条收集的内容包含以下字段：

```json
{
  "title": "文章标题",
  "content": "文章内容摘要",
  "link": "https://example.com/article/123",
  "date": "2024-01-01",
  "site_name": "网站名称",
  "collected_at": "20240101_120000",
  "extracted_at": "2024-01-01T12:00:00"
}
```

## 常见问题

### Q: 程序无法启动浏览器？
A: 确保已安装Chrome或Edge浏览器，程序会自动下载对应的WebDriver。

### Q: 登录失败？
A: 
1. 确保浏览器已保存登录信息
2. 检查登录选择器是否正确
3. 尝试手动登录一次，确保账号密码正确

### Q: 抓取不到内容？
A:
1. 使用浏览器开发者工具检查页面结构
2. 调整CSS选择器
3. 检查网站是否有反爬虫机制
4. 尝试增加等待时间

### Q: 如何获取CSS选择器？
A:
1. 打开浏览器开发者工具（F12）
2. 点击元素选择工具
3. 选择要抓取的内容
4. 右键选择"Copy selector"

### Q: 程序占用资源过多？
A:
1. 设置 `headless: true` 启用无头模式
2. 减少并发网站数量
3. 增加请求间隔时间
4. 定期清理旧数据

## 高级功能

### 1. 批量导出数据

```python
from src.storage import StorageManager

storage = StorageManager()
storage.export_all_data('all_data.json', 'json')
storage.export_all_data('all_data.csv', 'csv')
```

### 2. 自定义通知

在 `system.yaml` 中配置邮件通知：

```yaml
notification:
  enabled: true
  email:
    smtp_server: "smtp.gmail.com"
    username: "your_email@gmail.com"
    password: "your_app_password"
    to_email: "recipient@gmail.com"
```

### 3. 配置验证

```python
from src.collector import WebCollector
from src.config_manager import ConfigManager

collector = WebCollector()
config_manager = ConfigManager()

# 验证网站配置
site_config = config_manager.get_site_config('my_site')
result = collector.validate_site_config(site_config)
print(result)

# 测试网站配置
test_result = collector.test_site_config(site_config)
print(test_result)
```

## 安全注意事项

1. **账号安全**：程序使用浏览器保存的登录信息，请确保计算机安全
2. **访问频率**：避免过于频繁的请求，遵守网站的robots.txt
3. **数据隐私**：收集的数据仅保存在本地，请妥善保管
4. **合规使用**：请遵守相关网站的使用条款和法律法规

## 技术架构

```
网站内容收集器
├── main.py              # 主程序入口
├── src/
│   ├── config_manager.py    # 配置管理
│   ├── browser_manager.py   # 浏览器控制
│   ├── content_parser.py    # 内容解析
│   ├── collector.py         # 收集器核心
│   └── storage.py           # 数据存储
├── config/
│   ├── sites.yaml          # 网站配置
│   └── system.yaml         # 系统配置
├── data/                   # 数据存储目录
├── logs/                   # 日志目录
└── requirements.txt        # 依赖包
```

## 更新日志

### v1.0.0
- 初始版本发布
- 支持基本的网站内容收集功能
- 支持浏览器自动化和定时任务
- 支持多种数据存储格式

## 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。

## 联系方式

如有问题或建议，请通过GitHub Issues联系。