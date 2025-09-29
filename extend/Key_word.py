import allure
from time import sleep

import numpy as np
import gc

import pytest

from core.GlobaContext import Context, g_context
from selenium.webdriver.support.wait import WebDriverWait
from appium.webdriver.common.appiumby import AppiumBy
import cv2
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import TimeoutException

from core.conftest import IOSHomePage


class KeyWord():
    def __init__(self):
        self.driver = getattr(Context, 'driver')
        self.wait = WebDriverWait(self.driver, 10,1)
        self.device_type = getattr(Context, 'device_type')
    global gcc
    gcc = g_context()

    #点击事件
    @allure.step("点击元素")
    def Click_Element(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME,kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH,kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME,kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'ios_predicate':
                kw = (AppiumBy.IOS_PREDICATE,kwargs["目标对象"])
            elif kwargs['定位方式'].lower() == 'coord':
                self.driver.execute_script('mobile: tap',kwargs['目标对象'])
                return
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'coord':
                self.driver.execute_script("mobile: clickGesture", kwargs['目标对象'])
                return
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR, kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        try:
            if kwargs['index'] is not None:
                self.wait.until(lambda x: x.find_elements(*kw))[int(kwargs['index'])].click()
        except Exception:
            self.wait.until(lambda x: x.find_element(*kw)).click()

    #双击事件
    @allure.step("双击元素")
    def DoubleClick_Element(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = ("mobile: doubleTap",{'elementId':self.driver.find_element(AppiumBy.NAME,kwargs['目标对象']).id})
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = ("mobile: doubleTap",{'elementId':self.driver.find_element(AppiumBy.XPATH,kwargs['目标对象']).id})
            elif kwargs['定位方式'].lower() == 'type':
                kw = ("mobile: doubleTap",{'elementId':self.driver.find_element(AppiumBy.CLASS_NAME,kwargs['目标对象']).id})
            elif kwargs['定位方式'].lower() == 'coord':
                kw = ("mobile: doubleTap",kwargs["目标对象"])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
            self.driver.execute_script(*kw)
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
                element = self.driver.find_element(*kw)
                kw = ("mobile: doubleClickGesture", {'elementId': element.id})
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
                element = self.driver.find_element(*kw)
                kw = ("mobile: doubleClickGesture", {'elementId': element.id})
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
                element = self.driver.find_element(*kw)
                kw = ("mobile: doubleClickGesture", {'elementId': element.id})
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR, kwargs['目标对象'])
                element = self.driver.find_element(*kw)
                kw = ("mobile: doubleClickGesture", {'elementId': element.id})
            elif kwargs['定位方式'].lower() == 'coord':
                kw = ("mobile: doubleClickGesture", kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
            self.wait.until(lambda x: x.execute_script(*kw))

    #长按元素事件
    @allure.step("长按事件")
    def LongPress_Element(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = ("mobile: touchAndHold",{'elementId':self.driver.find_element(AppiumBy.NAME,kwargs['目标对象']).id,'duration':int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = ("mobile: touchAndHold",{'elementId':self.driver.find_element(AppiumBy.XPATH,kwargs['目标对象']).id,'duration':int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'type':
                kw = ("mobile: touchAndHold",{'elementId':self.driver.find_element(AppiumBy.CLASS_NAME,kwargs['目标对象']).id,'duration':int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'coord':
                kk = kwargs["目标对象"] #kwargs["目标对象"] 是一个字典，多传入的时间需要加进字典中，所以做一个重新赋值处理
                kk["duration"] = kwargs["时间"]
                kw = ("mobile: touchAndHold",kk)
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
                element = self.wait.until(lambda x: x.find_element(*kw))
                kw = ("mobile: longClickGesture", {'elementId': element.id, "duration": int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
                element = self.wait.until(lambda x: x.find_element(*kw))
                kw = ("mobile: longClickGesture", {'elementId': element.id, "duration": int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
                element = self.wait.until(lambda x: x.find_element(*kw))
                kw = ("mobile: longClickGesture", {'elementId': element.id, "duration": int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR, kwargs['目标对象'])
                element = self.wait.until(lambda x: x.find_element(*kw))
                kw = ("mobile: longClickGesture", {'elementId': element.id, "duration": int(kwargs['时间'])})
            elif kwargs['定位方式'].lower() == 'coord':
                kk = kwargs["目标对象"] #kwargs["目标对象"] 是一个字典，多传入的时间需要加进字典中，所以做一个重新赋值处理
                kk["时间"] = kwargs["时间"]
                kw = ("mobile: longClickGesture",kk)
            else:
                assert False, f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        self.driver.execute_script(*kw)

    #滑动事件
    @allure.step("滑动事件")
    def SlideCoord_Element(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs["定位方式"].lower() == 'coord':
                coord_data = kwargs["目标对象"]
                coord_data["duration"] = 1.0
            elif kwargs["定位方式"].lower() == 'class_name':
                kw = (AppiumBy.CLASS_NAME,kwargs["目标对象"])
                element = self.wait.until(lambda x: x.find_element(*kw))
                self.driver.execute_script("mobile: swipe", {"element": element.id, "direction": kwargs["方向"]})
                return
            elif kwargs["定位方式"].lower() == 'name':
                kw = (AppiumBy.NAME,kwargs["目标对象"])
                element = self.wait.until(lambda x: x.find_element(*kw))
                self.driver.execute_script("mobile: swipe", {"element": element.id, "direction": kwargs["方向"]})
                return
            elif kwargs["定位方式"].lower() == 'xpath':
                kw = (AppiumBy.XPATH,kwargs["目标对象"])
                element = self.wait.until(lambda x: x.find_element(*kw))
                self.driver.execute_script("mobile: swipe", {"element": element.id, "direction": kwargs["方向"]})
                return
            else:
                raise AssertionError("滑动调用方法非-COORD")
            self.driver.execute_script("mobile: dragFromToForDuration", coord_data)
        else:
            if kwargs["定位方式"].lower() == 'coord':
                coord_data = {}
                coord_data["startX"] = kwargs['目标对象']['fromX']
                coord_data["startY"] = kwargs['目标对象']['fromY']
                coord_data["endX"] = kwargs['目标对象']['toX']
                coord_data["endY"] = kwargs['目标对象']['toY']
                kw = ("mobile: dragGesture",coord_data)
            else:
                raise AssertionError("滑动错做调用方法非-COORD")
            self.driver.execute_script(*kw)

    #强制等待
    @allure.step("强制等待")
    def wait_sleep(self,**kwargs):
        sleep(int(kwargs['数据内容']))

    #获取实际结果
    @allure.step("获取实际结果-text")
    def assert_expected_result(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME, kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR,kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        expected_result = []
        try:
            eles = self.wait.until(lambda x: x.find_elements(*kw))
            eles = list(eles)
        except Exception:
            try:
                eles = self.wait.until(lambda x: x.find_elements(*kw))
            except Exception:
                print(Exception)
        try:
            for ele in eles:
                expected_result.append(ele.text)
        except Exception:
            print(Exception)
        gcc.set_dict('ReturnResult',expected_result[0])
        return (expected_result[0])

    #获取实际元素Value
    @allure.step("获取实际结果-value")
    def assert_expected_result_value(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME, kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR,kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        expected_result = []
        try:
            eles = self.wait.until(lambda x: x.find_elements(*kw))
            eles = list(eles)
        except Exception:
            try:
                eles = self.wait.until(lambda x: x.find_elements(*kw))
            except Exception:
                print(Exception)
        try:
            for ele in eles:
                expected_result.append(ele.get_attribute("value"))
        except Exception:
            print(Exception)
        gcc.set_dict('ReturnResult',expected_result[0])
        return (expected_result[0])


    #获取实际元素Value
    @allure.step("获取实际结果-name")
    def assert_expected_result_name(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME, kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR,kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        expected_result = []
        try:
            eles = self.wait.until(lambda x: x.find_elements(*kw))
            eles = list(eles)
        except Exception:
            try:
                eles = self.wait.until(lambda x: x.find_elements(*kw))
            except Exception:
                print(Exception)
        try:
            for ele in eles:
                expected_result.append(ele.get_attribute("name"))
        except Exception:
            print(Exception)
        gcc.set_dict('ReturnResult',expected_result[0])
        return (expected_result[0])


    #想目标元素输入内容
    @allure.step("输入内容")
    def Sendkeys_Element(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME, kwargs['目标对象'])
            elif kwargs["定位方式"].lower() == 'ios_predicate':
                kw = (AppiumBy.IOS_PREDICATE,kwargs["目标对象"])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR,kwargs['目标对象'])
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        self.wait.until(lambda x: x.find_element(*kw)).send_keys(kwargs["数据内容"])


    #结果进行断言
    @allure.step("断言结果")
    def assert_text_comparators(self,**kwargs):
        comparators = {
            '>': lambda x,y: x>y,
            '<': lambda x,y: x<y,
            '>=': lambda x,y: x>=y,
            '<=': lambda x,y: x<=y,
            '==': lambda x,y: x==y,
            '!=': lambda x,y: x!=y,
            'in': lambda x,y: x in y,
            'not in': lambda x,y: x not in y
        }
        if kwargs['op_stp'] not in comparators:
            raise ValueError('没有对应操作符号')
        msg = kwargs.get('msg',None)
        if not comparators[kwargs['op_stp']](kwargs['实际结果'],kwargs['预期结果']):
            if msg is None:
                raise AssertionError(msg)
            else:
                raise AssertionError('断言失败')

    #通过图片识别断言
    @allure.step("图像断言校验")
    def screenshotsree(self,**kwargs):
        Expectimg = cv2.imread(kwargs['filepath'])
        Readlity = self.driver.get_screenshot_as_png()

        image_array = np.fromstring(Readlity, dtype=np.uint8)
        screenshot = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        templaye = Expectimg
        templaye_gray = cv2.cvtColor(templaye, cv2.COLOR_BGR2GRAY)
        screenshot_gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)

        res = cv2.matchTemplate(screenshot, templaye, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

        threshold = float(kwargs['相似比例'])
        if max_val > threshold:
            del screenshot, screenshot_gray, templaye, templaye_gray, res
            gc.collect()
        else:
            assert 1 == 0,"页面元素与预期元素不符！"

    @allure.step("等待某元素出现后消失")
    def ShowDisappear_Element(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME, kwargs['目标对象'])
            else:
                assert False, f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        else:
            if kwargs['定位方式'].lower() == 'id':
                kw = (AppiumBy.ID, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH, kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'android_uiautomator':
                kw = (AppiumBy.ANDROID_UIAUTOMATOR, kwargs['目标对象'])
            else:
                assert False, f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        try:
            overlay = WebDriverWait(self.driver, 10, poll_frequency=1).until(
                lambda x: x.find_elements(*kw))
            if overlay:
                WebDriverWait(self.driver, 30, 1).until(
                    EC.invisibility_of_element_located(
                        kw
                    )
                )
        except TimeoutException:
            return


    @allure.step("关闭或调起app")
    def OperationApp(self,**kwargs):
        if kwargs["动作"].lower() == 'open':
            self.driver.activate_app(kwargs["bundleID"])
        elif kwargs["动作"].lower() == 'close':
            self.driver.terminate_app(kwargs["bundleID"])
        else:
            assert False, f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'

    @allure.step("ios文本框输入")
    def IOS_Send_text(self,**kwargs):
        if self.device_type == "iPhone":
            if kwargs['定位方式'].lower() == 'name':
                kw = (AppiumBy.NAME,kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'xpath':
                kw = (AppiumBy.XPATH,kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'type':
                kw = (AppiumBy.CLASS_NAME,kwargs['目标对象'])
            elif kwargs['定位方式'].lower() == 'ios_predicate':
                kw = (AppiumBy.IOS_PREDICATE,kwargs["目标对象"])
            elif kwargs['定位方式'].lower() == 'coord':
                self.driver.execute_script('mobile: tap',kwargs['目标对象'])
                return
            else:
                assert False,f'传入方法，库不存在。传入方法：{kwargs["定位方式"]}'
        try:
            if kwargs['index'] is not None:
                self.wait.until(lambda x: x.find_elements(*kw))[int(kwargs['index'])].click()
        except Exception:
            self.wait.until(lambda x: x.find_element(*kw)).click()
        sleep(1)
        self.driver.execute_script('mobile: keys',{"keys":list(f"{kwargs['数据内容']}")})
