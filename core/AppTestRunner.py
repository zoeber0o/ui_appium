import ast
from selenium.webdriver.support.wait import WebDriverWait
import allure
import pytest
from core.GlobaContext import g_context, Context
from extend.Key_word import KeyWord
from untils.DynamicTitle import dynametitle
from untils.VarRender import ReFresh, LineBreakProcessing


class TestRunner():

    def test_case_execute(self,FixtureManagement,case_info):
        #数据的准备
        global driver,wait
        driver = getattr(Context,'driver')
        wait = WebDriverWait(driver, 10, 0.5)
        #生成测试用例的标题
        dynametitle(case_info)
        #关键字实例化
        kw = KeyWord()
        gc = g_context()
        #获取ddt 的测试用例数据
        caseinfo = case_info.get('context',{})
        try:
            #获得用例的操作步骤
            steps = case_info.get('steps',None)
            context = gc.show_dic()
            #把ddt数据加载到渲染源中
            context.update(caseinfo)
            #获得所有的操作步骤名
            for step in steps:
                step_name = list(step.keys())[0]
                setp_value = list(step.values())[0]
                setp_value = LineBreakProcessing(setp_value)
                with allure.step(step_name):
                    #获取在关键字中调用的函数名
                    def_name = setp_value['关键字']
                    #def——name 是否在关键字文件 keyword 中存在，存在就调用，不存在就提示
                    try:
                        key_func = kw.__getattribute__(def_name)

                    except Exception as e:
                        assert False,f"没有对应的关键字方法{e}"
                key_func(**setp_value)
        except Exception as e:
            assert False,f"用例数据转化失败！{e}"
        finally:
            print('----------------------用例执行结束---------------------')

