import pytest
from appium.options.ios import XCUITestOptions
from appium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
import allure
from appium.options.android import UiAutomator2Options
from core.GlobaContext import Context
from parse.Devices_info import *
from allure_commons._allure import attach
from allure_commons.types import AttachmentType as attachment_type
from parse.yamlcaseParse import Read_context_from_yaml
from appium.webdriver.common.appiumby import AppiumBy
from time import sleep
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
            driver.execute_script("mobile: clearApp", {"appId": android_activity})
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

@pytest.fixture(scope="function")
def IOSKeyBoardPage():
    driver = getattr(Context, "driver")
    wait = WebDriverWait(driver, 10, 0.5)
    try:
        wait.until(lambda x: x.find_element(AppiumBy.NAME,"列表"))
    except Exception:
        driver.activate_app("com.apple.reminders")
    sleep(1)
    #唤起键盘
    driver.execute_script("mobile: tap",{"x":195,"y":307})
    sleep(1)
    try:
        if KeyWord().screenshotsree('./parse/IOS_photos/keyboradFullAccessAllowedtitle.png',0.8): #判断是不是在允许完全访问状态
            sleep(0.5)
            driver.execute_script("mobile: tap", {"x": 305, "y": 488}) #点击去开启
            sleep(0.5)
            KeyWord().screenshotsree("./parse/IOS_photos/keyboradFullAccessAllowedpop.png", 0.8)  # 权限引导弹窗断言
            sleep(0.5)
            driver.execute_script("mobile: tap", {"x": 184, "y": 683}) #点击去设置
            sleep(1)
            try:
                WebDriverWait(driver, 10, 1).until(lambda x: x.find_element(AppiumBy.NAME, "KEYBOARDS")).click() #判断是否跳转到正确的设置页
            except TimeoutException:
                driver.terminate_app("com.apple.Preferences") #杀掉设置页
                driver.activate_app("com.apple.reminders") #唤起记事本
                driver.execute_script("mobile: tap", {"x": 195, "y": 307}) #唤起键盘
                sleep(0.5)
                driver.execute_script("mobile: tap", {"x": 305, "y": 488}) #点击允许完全访问按钮
                driver.execute_script("mobile: tap", {"x": 184, "y": 683}) #点击跳转到设置页
                WebDriverWait(driver, 10, 1).until(lambda x: x.find_element(AppiumBy.NAME, "KEYBOARDS")).click() #点击键盘选项
            WebDriverWait(driver, 10, 1).until(
                lambda x: x.find_element(AppiumBy.XPATH, '//XCUIElementTypeSwitch[@name="允许完全访问"]')).click() #点击允许完全访问button
            WebDriverWait(driver, 10, 1).until(lambda x: x.find_element(AppiumBy.NAME, "妙回输入法")).click() #点击返回按钮
            driver.activate_app("com.apple.reminders")
            sleep(1)
            # 唤起键盘
            driver.execute_script("mobile: tap", {"x": 195, "y": 307})
        elif KeyWord().screenshotsree('./parse/IOS_photos/keyboradvippop.png',0.8):

            pass
        elif KeyWord().screenshotsree('./parse/IOS_photos/keyboradjintai.png',0.8):
            driver.execute_script("mobile: tap", {"x": 288, "y": 509})
            pass
        else:
            ed = wait.until(lambda x: x.find_element(AppiumBy.NAME,"下一个键盘"))
            driver.execute_script("mobile: longPress",{"elementId": ed.id,"duration": 1})
            #Chatterly — 妙回输入法, 中文
            wait.until(lambda  x: x.find_element(AppiumBy.NAME,'Chatterly — 妙回输入法, 中文')).click()
    except Exception:
        raise Exception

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




