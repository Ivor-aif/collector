# 网站内容收集器 - 安装指南

## 系统要求

- Windows 10/11
- Python 3.8 或更高版本
- Chrome 或 Edge 浏览器

## 安装步骤

### 1. 安装 Python

如果您的系统中没有安装 Python，请按以下步骤安装：

#### 方法一：从官网下载（推荐）

1. 访问 [Python 官网](https://www.python.org/downloads/)
2. 下载最新版本的 Python（3.8 或更高版本）
3. 运行安装程序，**重要：勾选 "Add Python to PATH"**
4. 完成安装后，重启命令提示符

#### 方法二：使用 Microsoft Store

1. 打开 Microsoft Store
2. 搜索 "Python"
3. 安装 Python 3.x

### 2. 验证 Python 安装

打开命令提示符（cmd）或 PowerShell，运行以下命令：

```bash
python --version
```

或者：

```bash
py --version
```

如果显示 Python 版本号，说明安装成功。

### 3. 安装项目依赖

在项目目录中运行：

```bash
pip install -r requirements.txt
```

或者：

```bash
python -m pip install -r requirements.txt
```

### 4. 运行基础测试

```bash
python test_basic.py
```

如果所有测试通过，说明系统配置正确。

## 快速开始

### 1. 配置网站

运行配置工具：

```bash
python config_tool.py
```

按照提示添加要收集的网站。

### 2. 测试收集

运行一次性收集测试：

```bash
python main.py --run-once
```

### 3. 启动定时收集

```bash
python main.py --start-scheduler
```

### 4. 查看收集状态

```bash
python main.py --status
```

## 常见问题

### Q: 提示 "pip 不是内部或外部命令"

**A:** Python 没有正确安装或没有添加到 PATH。请重新安装 Python 并确保勾选 "Add Python to PATH"。

### Q: 提示 "python 不是内部或外部命令"

**A:** 同上，或者尝试使用 `py` 命令代替 `python`。

### Q: 安装依赖时出现权限错误

**A:** 尝试使用管理员权限运行命令提示符，或者使用：

```bash
pip install --user -r requirements.txt
```

### Q: 安装时提示需要 Microsoft Visual C++ 14.0

**A:** 这通常是因为某些包需要编译。解决方案：

1. **推荐方案**：项目已经移除了需要编译的 lxml 包，直接安装即可
2. **如果仍有问题**：安装 Microsoft C++ Build Tools
   - 访问：https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - 下载并安装 "Microsoft C++ Build Tools"
3. **替代方案**：使用预编译的包
   ```bash
   pip install --only-binary=all -r requirements.txt
   ```

### Q: Chrome 或 Edge 浏览器启动失败

**A:** 确保已安装 Chrome 或 Edge 浏览器，并且版本较新。程序会自动下载对应的 WebDriver。

### Q: 网站登录失败

**A:** 
1. 确保浏览器中已保存登录凭据
2. 检查网站配置中的选择器是否正确
3. 某些网站可能有反爬虫机制，需要调整配置

## 目录结构

```
collector/
├── main.py              # 主程序入口
├── config_tool.py       # 配置工具
├── test_basic.py        # 基础测试脚本
├── requirements.txt     # Python 依赖
├── README.md           # 项目说明
├── INSTALL.md          # 安装指南（本文件）
├── src/                # 源代码目录
│   ├── __init__.py
│   ├── config_manager.py    # 配置管理
│   ├── browser_manager.py   # 浏览器控制
│   ├── content_parser.py    # 内容解析
│   ├── collector.py         # 内容收集
│   └── storage.py           # 数据存储
├── config/             # 配置文件目录
│   ├── sites.yaml      # 网站配置
│   └── system.yaml     # 系统配置
└── data/               # 数据存储目录（自动创建）
```

## 技术支持

如果遇到问题，请：

1. 首先运行 `python test_basic.py` 检查基础配置
2. 查看 `logs/` 目录中的日志文件
3. 检查配置文件是否正确
4. 确保网络连接正常

## 安全提示

- 本工具使用您浏览器中保存的登录凭据
- 收集的数据仅保存在本地
- 请遵守网站的使用条款和 robots.txt
- 建议设置合理的收集频率，避免对网站造成负担