import os
from  allure_combine import combine_allure
import pytest
from core.caseplugin import CasePlugin

pytest_args = ['-vs','--capture=sys',
               '--clean-alluredir',
               '--alluredir=allure-results',
               '--disable-warnings',
               '-W ignore',
               './core/AppTestRunner.py' ,
               '--devicetype=iPhone', #配置当前测试设备类型 iPhone or  Android
               '--casepath=./examples/miaohui_project/IOS' #配置读取的测试用例地址 IOS or Android
]
pytest.main(pytest_args,plugins= [CasePlugin()])
os.system('allure generate -c -o allure-appreport')
