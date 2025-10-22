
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

# os.system("pmset displaysleepnow")
# sleep(1800)
# os.system("caffeinate -u -t 1")
# print('1')
options = UiAutomator2Options()
options.set_capability("platformName", android_formName)
options.set_capability("platformVersion", android_version)
options.set_capability("deviceName", android_devicesName)
options.set_capability("automationName", "UiAutomator2")
options.set_capability("appActivity", android_activity)
options.set_capability("appPackage", android_package)
options.set_capability("noReset", True)
url = "http://127.0.0.1:4723"
android_package = 'com.ss.android.lark'
android_activity = 'com.ss.android.lark.main.app.MainActivity'
options.set_capability("appPackage", android_package)
options.set_capability("appActivity", android_activity)
driver = webdriver.Remote(url, options=options)
wait = WebDriverWait(driver, 10, 0.5)
sleep(10)
driver.quit()
# os.system("pmset displaysleepnow")
