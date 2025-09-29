'''
内置钩子函数，所有的方法名和参数名都可以修改
是pytest 自带的，执行用例之前会自动的进行调用
'''
from email.policy import default

from core.GlobaContext import g_context, Context
from parse.yamlcaseParse import yaml_case_parser


class CasePlugin(object):
    #生成pytest 中的参数
    def pytest_addoption(self, parser):
        parser.addoption('--devicetype',action = 'store',default='iphone',help='设备类型')
        parser.addoption('--casepath',action = 'store',default='./examples/yaml_ex',help='测试用例目录')

    #调用测试用例，并且对测试用例参数化
    def pytest_generate_tests(self, metafunc):
        device_type = metafunc.config.getoption('devicetype')
        case_path = metafunc.config.getoption('casepath')
        setattr(Context,'device_type',device_type)

        #测试用例解析器
        data = yaml_case_parser(case_path)
        #获取fixture
        fx_lists = []
        for info in data['case_info']:
            for k, v in info.items():
                if k == 'fixture':
                    fx_lists.append([v])
                else:
                    pass
        if 'FixtureManagement' in metafunc.fixturenames:
            # 一次性参数化两个入参，按索引一一配对，不做笛卡尔积
            paired = list(zip(data['case_info'], fx_lists))
            metafunc.parametrize(
                ('case_info', 'FixtureManagement'),
                paired,
                ids=data['case_name'],
                indirect=['FixtureManagement'], #讲paired 传入 FixtureManagement 方法
                scope='function'
            )
        else:
            # 仅有 case_info 的老逻辑照旧
            metafunc.parametrize('case_info', data['case_info'], ids=data['case_name'])



    #兼容中文-转码
    def pytest_collection_modifyitems(self, items):
        for item in items:
            item.name = item.name.encode('utf-8').decode('unicode-escape')
            item._nodeid = item._nodeid.encode('utf-8').decode('unicode-escape')

