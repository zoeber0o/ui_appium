import os
from time import sleep
import time
from appium.options.android import UiAutomator2Options
from parse.Devices_info import *
from appium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from appium.webdriver.common.appiumby import AppiumBy
import cv2
import numpy as np

options = UiAutomator2Options()
options.set_capability("platformName", android_formName)
options.set_capability("platformVersion", android_version)
options.set_capability("deviceName", android_devicesName)
options.set_capability("automationName", "UiAutomator2")
options.set_capability("appActivity", android_activity)
options.set_capability("appPackage", android_package)
options.set_capability("noReset", True)
options.set_capability("waitForIdleTimeout", 0)
options.set_capability("waitForNavigationTimeout", 0)
options.set_capability("ignoreUnimportantViews", True)
options.set_capability("disableAndroidWatchers", True)
url = "http://127.0.0.1:4723"

def sereent(filepath,driver):
    Expectimg = cv2.imread(filepath)
    Readlity = driver.get_screenshot_as_png()

    image_array = np.fromstring(Readlity, dtype=np.uint8)
    screenshot = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    templaye = Expectimg
    templaye_gray = cv2.cvtColor(templaye, cv2.COLOR_BGR2GRAY)
    screenshot_gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)

    res = cv2.matchTemplate(screenshot_gray, templaye_gray, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

    threshold = 0.8
    if max_val > threshold:
        cv2.imwrite(f"succes_test.png", screenshot)
        del screenshot, screenshot_gray, templaye, templaye_gray, res
        return True
    else:
        cv2.imwrite(f"fail_test.png", screenshot)
        return False

def PermissionVerification():
    android_package = 'com.ss.android.ugc.aweme'
    android_activity = 'com.ss.android.ugc.aweme.main.MainActivity'
    # android_devicesName = 'HarmonyDevice'
    options.set_capability("appPackage", android_package)
    options.set_capability("appActivity", android_activity)
    options.set_capability("ignoreHiddenApiPolicyError",True)
    options.set_capability("unlockType", 'pattern')
    options.set_capability("unlockKey", pattern)

    # options.set_capability("deviceName", android_devicesName)
    # options.set_capability("udid", "29Q0223902023525")
    # android_devicesName = "29Q0223902023525"
    driver = webdriver.Remote(url, options=options)
    wait = WebDriverWait(driver, 10, 0.5)
    os.system(
        f'adb -s {android_devicesName} shell am start '
        '-a android.intent.action.VIEW '
        '-d "snssdk1128://chat/?uid=7458647385288590396" '
        'com.ss.android.ugc.aweme'
    )



    sleep(5)
    wait.until(lambda x: x.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("zoe").instance(1)')).click()
    wait.until(lambda x: x.find_element(AppiumBy.ID,'com.ss.android.ugc.aweme:id/msg_et')).click()
    wait.until(lambda x: x.find_element(AppiumBy.ID,'com.ss.android.ugc.aweme:id/msg_et')).click()
    sleep(1)
    os.system(f'adb -s {android_devicesName} shell input tap 275 1045')
    sleep(1)
    try:
        wait.until(lambda x: x.find_element(AppiumBy.ID,'com.miaohui.smartkeyboard:id/textView33'))
        Readlity = driver.get_screenshot_as_png()
        image_array = np.frombuffer(Readlity, dtype=np.uint8)
        screenshot = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        cv2.imwrite(f"file_test.png", screenshot)
        driver.terminate_app("com.ss.android.ugc.aweme")
        driver.execute_script("mobile: shell", {
            "command": "input",
            "args": ["keyevent", "223"]
        })
        driver.quit()
        return False
    except Exception as e:
        Readlity = driver.get_screenshot_as_png()
        image_array = np.frombuffer(Readlity, dtype=np.uint8)
        screenshot = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        cv2.imwrite(f"succes_test.png", screenshot)
        driver.terminate_app("com.ss.android.ugc.aweme")
        driver.execute_script("mobile: shell", {
            "command": "input",
            "args": ["keyevent", "223"]
        })
        driver.quit()
        return True


def CycleRun():
    start_interval = 60  # 初始间隔，单位秒（默认1分钟）
    step = 60  # 每次递增多少秒（默认每次+1分钟）
    max_interval = 7200  # 最大间隔（默认10分钟）
    max_times = None  # 最大执行次数（None 表示无限）
    """
    递增间隔轮询通用函数
    :param task_func: 每次执行的任务函数
    :param start_interval: 起始间隔（秒）
    :param step: 每次递增（秒）
    :param max_interval: 最大间隔（秒）
    :param max_times: 最大执行次数
    """
    interval = start_interval
    count = 0

    while True:
        count += 1
        print(f"\n=== 第 {count} 次执行任务 ===")
        start = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print(f"[{start}] 正在执行任务...")
        res = PermissionVerification()
        if res == False:
            print(f'无障碍权限已经消失，当前熄屏权限阈值为{interval / 60:.1f} 分钟')
            break

        # 达到最大次数退出
        if interval >= max_interval:
            print(f"达到最大时间，执行次数为:{count}，停止轮询。")
            break
        # 睡眠递增时间
        print(f"下一次将在 {interval / 60} 分钟后执行。")
        time.sleep(interval)

        # 更新间隔
        interval = interval + step

if __name__ == '__main__':
    CycleRun()