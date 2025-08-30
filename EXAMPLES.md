# 使用示例

本文档提供了网站内容收集器的详细使用示例。

## 示例1：配置简单的新闻网站

### 场景
收集某个新闻网站的最新文章标题和链接。

### 配置步骤

1. 运行配置工具：
```bash
python config_tool.py
```

2. 选择 "1. 添加新网站"

3. 填写基本信息：
```
网站ID: news_site
网站名称: 示例新闻网站
网站URL: https://example-news.com
```

4. 登录配置：
```
是否需要登录？(y/n): n
```

5. 内容选择器配置：
```
标题选择器: .article-title
内容选择器: .article-summary
链接选择器: .article-title a
日期选择器: .article-date
```

6. 高级配置：
```
是否需要滚动加载更多内容？(y/n): n
是否进入详情页抓取完整内容？(y/n): n
是否启用此网站？(y/n): y
```

### 测试配置

```bash
python config_tool.py
```
选择 "5. 测试网站配置"，输入 `news_site` 进行测试。

## 示例2：配置需要登录的社交媒体网站

### 场景
收集微博的最新动态（需要登录）。

### 配置步骤

1. 首先在浏览器中登录微博并保存密码

2. 运行配置工具并添加网站：
```
网站ID: weibo
网站名称: 微博
网站URL: https://weibo.com
```

3. 登录配置：
```
是否需要登录？(y/n): y
登录页面URL: https://weibo.com/login.php
用户名输入框选择器: input[name="username"]
密码输入框选择器: input[name="password"]
登录按钮选择器: .btn-login
登录后等待时间: 5
```

4. 内容选择器：
```
标题选择器: .txt
内容选择器: .txt
链接选择器: .from a
日期选择器: .from a
```

5. 高级配置：
```
是否需要滚动加载更多内容？(y/n): y
最大滚动次数: 3
是否进入详情页抓取完整内容？(y/n): n
是否启用此网站？(y/n): y
```

## 示例3：配置技术博客网站

### 场景
收集 CSDN 博客的最新技术文章，并抓取完整内容。

### 配置步骤

```
网站ID: csdn
网站名称: CSDN博客
网站URL: https://blog.csdn.net

登录配置:
是否需要登录？(y/n): n

内容选择器:
标题选择器: .title-article
内容选择器: .article-item-box
链接选择器: .title-article a
日期选择器: .date

高级配置:
是否需要滚动加载更多内容？(y/n): y
最大滚动次数: 5
是否进入详情页抓取完整内容？(y/n): y
最大详情页数量: 10
是否启用此网站？(y/n): y
```

## 示例4：系统配置

### 定时任务配置

1. 每2小时执行一次：
```bash
python config_tool.py
```
选择 "6. 系统设置" -> "1. 定时任务设置" -> "2. 每2小时执行"

2. 每天指定时间执行（如：9点、12点、15点、18点）：
选择 "3. 每天指定时间执行"，输入：`9,12,15,18`

3. 自定义时间（如：每30分钟执行一次）：
选择 "4. 自定义"，输入：
```
小时: *
分钟: */30
秒: 0
```

### 浏览器配置

```bash
python config_tool.py
```
选择 "6. 系统设置" -> "2. 浏览器设置"

```
是否启用无头模式（后台运行）？(y/n): y
页面加载超时时间（秒）: 30
```

## 示例5：运行和管理

### 一次性收集

```bash
# 收集所有启用的网站
python main.py --run-once

# 收集指定网站
python main.py --run-once --sites news_site,weibo
```

### 启动定时收集

```bash
# 启动后台定时收集
python main.py --start-scheduler
```

### 查看状态

```bash
# 查看收集状态和统计
python main.py --status
```

### 停止定时收集

```bash
# 停止定时任务
python main.py --stop-scheduler
```

## 示例6：数据查看

### 查看收集的数据

收集的数据保存在 `data/` 目录中：

```
data/
├── news_site/
│   ├── 2024-01-20_news_site.json    # JSON格式
│   ├── 2024-01-20_news_site.csv     # CSV格式
│   └── 2024-01-20_news_site.html    # HTML格式
├── weibo/
│   └── ...
└── index.json                        # 收集历史索引
```

### 导出所有数据

```bash
python main.py --export-all
```

这会在 `data/exports/` 目录中创建一个包含所有数据的压缩文件。

## 示例7：故障排除

### 测试单个网站配置

```bash
python config_tool.py
```
选择 "5. 测试网站配置"，输入网站ID进行测试。

### 查看日志

```bash
# 查看最新日志
type logs\collector.log

# 查看错误日志
type logs\error.log
```

### 调试模式运行

```bash
# 启用详细日志
python main.py --run-once --debug
```

## 示例8：高级配置

### 自定义CSS选择器

使用浏览器开发者工具（F12）获取准确的选择器：

1. 打开目标网站
2. 按F12打开开发者工具
3. 点击元素选择器（箭头图标）
4. 点击要选择的元素
5. 在Elements面板中右键选择 "Copy" -> "Copy selector"

### 处理动态加载内容

对于使用JavaScript动态加载的内容：

```yaml
# 在sites.yaml中添加
scroll_to_load: true
max_scroll_times: 5
wait_after_scroll: 2  # 滚动后等待时间
```

### 处理反爬虫机制

```yaml
# 在system.yaml中配置
browser:
  headless: false          # 使用有界面浏览器
  user_agent: "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
  implicit_wait: 10        # 增加等待时间
  
network:
  request_delay: 2         # 请求间隔
  random_delay: true       # 随机延迟
  max_retries: 3          # 最大重试次数
```

## 最佳实践

1. **测试优先**：添加新网站后先进行测试
2. **合理频率**：避免过于频繁的收集，建议至少间隔1小时
3. **选择器维护**：网站更新可能导致选择器失效，需要定期检查
4. **数据备份**：定期备份 `data/` 目录中的重要数据
5. **日志监控**：定期查看日志文件，及时发现问题
6. **遵守规则**：遵守网站的robots.txt和使用条款

## 常用命令速查

```bash
# 配置管理
python config_tool.py                    # 启动配置工具

# 运行收集
python main.py --run-once                # 一次性收集
python main.py --start-scheduler         # 启动定时收集
python main.py --stop-scheduler          # 停止定时收集
python main.py --status                  # 查看状态

# 测试和调试
python test_basic.py                     # 基础功能测试
python main.py --run-once --debug        # 调试模式运行

# 数据管理
python main.py --export-all              # 导出所有数据
python main.py --cleanup                 # 清理旧数据
```