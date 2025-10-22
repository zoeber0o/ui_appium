# UIAppium yaml驱动使用手册
## 📖 简介
ios 和 Android ui自动化通用框架，可以test，cli.py 控制执行 用例的路径以及设备类型。整体采用 yaml编写用例，元素属性和断言照片分离，用例处理+核心执行器 完成测试进行。
----------
## 🧱 项目结构
```plaintext
📦 ui_appium/
├── 📂 core/                           # 核心逻辑层
│   ├── AppTestRunner.py              # 测试执行器（调用 pytest / 解析 yaml）
│   ├── caseplugin.py                 # pytest 钩子函数文件，用于参数传递
│   ├── conftest.py                   # fixture 管理文件，统一管理 app & 用例 fixture
│   └── GlobaContext.py               # 全局参数存储与上下文管理
│
├── 📂 parse/                          # 数据解析与存储模块
│   ├── 📂 Android_Photos/            # Android 测试截图存放目录
│   │   └── xxx.png
│   ├── 📂 IOS_Photos/                # iOS 测试截图存放目录
│   │   └── xxx.png
│   ├── Devices_info.py               # 设备连接信息存储与处理
│   └── yamlcaseParse.py              # YAML 用例数据解析模块
│
├── 📂 examples/                       # 测试用例层（项目级别）
│   └── 📂 miaohui_project/            # 妙回 APP 测试项目
│       ├── 📂 Android/                # Android 用例集
│       │   └── test_xxx.py
│       ├── 📂 IOS/                    # iOS 用例集
│       │   └── test_xxx.py
│       └── 📂 test/                   # 通用 / 调试用例
│           └── test_demo.py
│
├── 📂 extend/                         # 扩展方法层
│   ├── Key_word.py                    # 动作关键字封装（iOS / Android 通用）
│   └── del_VIPapi.py                  # 删除 VIP 相关 API 封装
│
├── 📂 reports/                        # 测试报告输出
│   ├── allure-results/                # Allure 原始测试结果
│   └── allure-report/                 # Allure 可视化报告
│
├── 📂 utils/                          # 工具模块
│   ├── DynamicTitle.py                # Allure 动态标题配置
│   └── VarRender.py                   # 全局变量渲染与替换逻辑
│
├── cli.py                             # 框架命令行入口（pytest 启动入口）
├── requirements.txt                   # 项目依赖文件
└── README.md                          # 项目说明文档
```
---------
## 🚀 安装与运行
### inspector 元素获取
从安装到使用：[链接地址](https://blog.csdn.net/m0_64598636/article/details/136635804?ops_request_misc=%257B%2522request%255Fid%2522%253A%25223165b5325149c54a0908fef3f71ae583%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=3165b5325149c54a0908fef3f71ae583&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_positive~default-1-136635804-null-null.142^v102^pc_search_result_base1&utm_term=appium%20inspector%20%E4%BD%BF%E7%94%A8%E6%95%99%E7%A8%8B&spm=1018.2226.3001.4187)
### 创建虚拟环境
```shell
# 1️⃣ 进入项目目录
cd ~/Desktop/ui_appium

# 2️⃣ 创建虚拟环境（命名为 .venv）
python3 -m venv .venv

# 3️⃣ 激活虚拟环境
source .venv/bin/activate
```
### 安装依赖环境
```shell
# 1️⃣ 升级 pip
pip install --upgrade pip

# 2️⃣ 安装依赖（根据 requirements.txt）
pip install -r requirements.txt
```
-----------
## ⚙️ 使用示例
### 确认设备类型以及执行路径
修改cli.py 文件中，'--devicetype=Android' 和 '--casepath=./examples/miaohui_project/Android' 
```python
pytest_args = ['-vs','--capture=sys',
               '--clean-alluredir',
               '--alluredir=allure-results',
               '--disable-warnings',
               '-W ignore',
               './core/AppTestRunner.py' ,
               '--devicetype=Android', #配置当前测试设备类型 iPhone or  Android
               '--casepath=./examples/miaohui_project/Android' #配置读取的测试用例地址 IOS or Android ， test 为调试用例所用地址
]
```
确认正确后运行cli.py 文件即可
-------------
## 📊 报告与结果
使用allure 自动生成运行结果的html报告，可视化查看
allure-ressults 存储测试过程中产生的文件
allure-appreport 存储生成的报告，文件路径下- index.html 文件为报告用运行的结果
----------
## 🧑‍💻 yaml用例编写规范
### 用例的组成
    desc: -- 用例名称
    fixture: -- 该用例所需要的前置操作
    steps:
        - 步骤名称:
            ...
            ...
步骤规范具体参考 对应测试用例文件下的yaml_keyword_Format.yaml 文件

### 步骤调用的编写格式要求
    
## ❓常见问题
...
