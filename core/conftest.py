from appium.options.ios import XCUITestOptions
from appium import webdriver
from appium.options.android import UiAutomator2Options
from parse.Devices_info import *
from allure_commons._allure import attach
from allure_commons.types import AttachmentType as attachment_type
from parse.yamlcaseParse import Read_context_from_yaml
from extend.Key_word import *

#创建设备连接driver，存储到全局变量
@pytest.fixture(scope="session")
def Get_FirstDriver():
    device_type = getattr(Context, "device_type")
    if device_type == "iPhone":
        options = XCUITestOptions()
        options.set_capability("platformName", ios_formName)
        options.set_capability("platformVersion",ios_Version)
        options.set_capability("deviceName", ios_devicesName)
        options.set_capability("automationName", "XCUITest")
        options.set_capability("udid", ios_udid)
        options.set_capability("bundleId", ios_bundleID)
        options.set_capability("noReset", False)
        options.set_capability("useNewWDA", True) #对WDA 进程进行处理，调试时选择 True 正式运行选择 False
        options.set_capability("wdaLocalPort", 8100)
        options.set_capability("autoAcceptAlerts", True) # 自动同意系统弹窗
        url = "http://127.0.0.1:4723"
        driver = webdriver.Remote(url, options=options)
        wait = WebDriverWait(driver, 5, 0.5)
        driver.update_settings({
            "acceptAlertButtonSelector":
                "**/XCUIElementTypeButton[`label IN {'无线局域网与蜂窝网络','好','允许','OK','Allow','允许完全访问','允许粘贴'}`]"
        })
        setattr(Context, "driver", driver)
        yield driver, wait
        with allure.step("所有用例执行结束，关闭app"):
            driver.terminate_app("com.miaohui.smartkeyboard")
            driver.quit()
    elif device_type == "Android":
        options = UiAutomator2Options()
        options.set_capability("platformName", android_formName)
        options.set_capability("platformVersion", android_version)
        options.set_capability("deviceName", android_devicesName)
        options.set_capability("automationName", "UiAutomator2")
        options.set_capability("appActivity", android_activity)
        options.set_capability("appPackage", android_package)
        options.set_capability("noReset", False)
        url = "http://127.0.0.1:4723"
        driver = webdriver.Remote(url, options=options)
        wait = WebDriverWait(driver, 10, 0.5)
        setattr(Context, "driver", driver)
        yield driver, wait
        with allure.step("执行结束，清除app 数据"):
            # 关闭appa
            driver.terminate_app(android_activity)
            # 清空app 数据
            driver.execute_script("mobile: clearApp", {"appId": android_package})
            driver.quit()
    else:
        assert False,print(f"传入设备类型错误！当前传入的值：{device_type}")

#设置全局变量的钩子函数
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    # 初始化全局变量
    path = config.getoption('casepath')
    Read_context_from_yaml(path)
    print(">>> 全局 context 初始化完成:")


#fixture 激活器
@pytest.fixture
def FixtureManagement(request):
    """
    接收收集期注入的 ['IOSHomeSettingPage', ...]，
    在这里统一解析为 {name: value}，确保核心执行器启动前已就绪。
    """
    fx_names = request.param or []
    # 兼容多层嵌套列表：[[...]] / [[[...]]] 等
    while isinstance(fx_names, (list, tuple)) and len(fx_names) == 1 and isinstance(fx_names[0], (list, tuple)):
        fx_names = fx_names[0]
    resolved = {}
    for name in fx_names:
        if not name:
            continue
        # 关键：用 pytest 的依赖注入解析 fixture
        resolved[name] = request.getfixturevalue(name)
    return resolved


#首页前置动作
@pytest.fixture(scope="function")
def IOSHomePage():
    driver = getattr(Context, "driver")
    wait = WebDriverWait(driver, 10, 0.5)
    try:
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'打开微信试试'))
    except Exception:
        driver.terminate_app("com.miaohui.smartkeyboard")
        driver.activate_app("com.miaohui.smartkeyboard")
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'成为妙会员\n你一开口，TA就上头'))
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'vc back')).click()
    yield driver


#设置页前置动作
@pytest.fixture(scope="function")
def IOSHomeSettingPage():
    driver = getattr(Context, "driver")
    wait = WebDriverWait(driver, 10, 0.5)
    try:
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'无法在其他App切换到妙回输入法'))
    except Exception:
        driver.terminate_app("com.miaohui.smartkeyboard")
        driver.activate_app("com.miaohui.smartkeyboard")
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'成为妙会员\n你一开口，TA就上头'))
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'vc back')).click()
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'设置')).click()
    yield driver

#键盘页面前置动作
@pytest.fixture(scope="function")
def IOSKeyBoardPage():
    driver = getattr(Context, "driver")
    wait = WebDriverWait(driver, 10, 0.5)
    key = KeyWord()
    try:
        wait.until(lambda x: x.find_element(AppiumBy.NAME,"列表"))
    except Exception:
        driver.activate_app("com.apple.reminders")
    sleep(1)
    try:
        wait.until(lambda x: x.find_element(AppiumBy.NAME,'下一个键盘'))
    except Exception:
        #唤起键盘
        driver.execute_script("mobile: tap",{"x":195,"y":307})
    sleep(1)
    try:
        if cont_screenshotsree(filepath= './parse/IOS_photos/keyboradFullAccessAllowedtitle.png',相似比例 = 0.6): #判断是不是在允许完全访问状态
            pass
        elif cont_screenshotsree(filepath= './parse/IOS_photos/keyboradvippop.png',相似比例 =0.6):
            driver.execute_script("mobile: tap",{"x":340,"y":553})
            pass
        elif cont_screenshotsree(filepath= './parse/IOS_photos/keyboradjintai.png',相似比例 =0.6):
            pass
        else:
            ed = wait.until(lambda x: x.find_element(AppiumBy.NAME,"下一个键盘"))
            driver.execute_script("mobile: touchAndHold",{"elementId": ed.id,"duration": 1})
            #Chatterly — 妙回输入法, 中文
            wait.until(lambda  x: x.find_element(AppiumBy.NAME,'Chatterly — 妙回输入法, 中文')).click()
    except Exception:
        raise "键盘页面断言失败！"
    yield driver



#失败截图钩子函数
@pytest.hookimpl(tryfirst=True,hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    rep = outcome.get_result()
    #判断用例调用阶段失败时
    if rep.when == "call" and rep.outcome != "passed":
        #从 Context 对象中获取driver
        driver = getattr(Context,"driver")
        # 对当前屏幕截图
        screenshot = driver.get_screenshot_as_png()
        attach(screenshot,name = "异常截屏",attachment_type = attachment_type.PNG)



def cont_screenshotsree(**kwargs):
    driver = getattr(Context, "driver")
    Expectimg = cv2.imread(kwargs['filepath'])
    Readlity = driver.get_screenshot_as_png()

    image_array = np.fromstring(Readlity, dtype=np.uint8)
    screenshot = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    templaye = Expectimg
    templaye_gray = cv2.cvtColor(templaye, cv2.COLOR_BGR2GRAY)
    screenshot_gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)

    res = cv2.matchTemplate(screenshot_gray, templaye_gray, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

    threshold = float(kwargs['相似比例'])
    if max_val > threshold:
        del screenshot, screenshot_gray, templaye, templaye_gray, res
        gc.collect()
        return True
    else:
        return False

