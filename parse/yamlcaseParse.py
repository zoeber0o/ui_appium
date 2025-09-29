import copy
import os
import uuid
import yaml
from core.GlobaContext import g_context

gc = g_context()

#加载所有的context 中的内容存储到全局变量中
def Read_context_from_yaml(filepath):
    try:
        yaml_file_path = os.path.join(filepath, "context.yaml")
        with open(yaml_file_path, "r") as f:
            yaml_data = yaml.safe_load(f)
            if yaml_data:gc.set_by_divt(yaml_data)
    except Exception:
        print("Conttext文件加载失败")
    else:
        return yaml_data

#读取目录下满足条件的文件,格式化为测试用例
def load_yaml_files(filepath):
    #定义一个列表变量存储所有用例
    yaml_casenameinfos = []
    #读取全局变量context.py
    filename = []
    sum_files = os.listdir(filepath)
    for file in sum_files:
        if file.endswith(".yaml") and file.split("_")[0].isdigit():
            file_number = int(file.split("_")[0])
            filename.append((file_number,file))
    filename.sort()
    filenames = [file[-1] for file in filename]
    #读取文件内容
    for filename in filenames:
        file_path = os.path.join(filepath, filename)
        with open(file_path, "r",encoding= 'UTF-8') as f:
            caseinfo = yaml.full_load(f)
            yaml_casenameinfos.append(caseinfo)
    return yaml_casenameinfos
    #独处某个目录下满足数字开头.yaml的文件名


def yaml_case_parser(filepath):
    '''

    :param filepath: 文件的路径
    :return: {
        "case_info":case_info #所有的测试用例
        "case_name":case_name #所有测试用例的标题
    }
    '''
    case_info = []
    case_name = []
    #获得所有测试用例文件内容
    yaml_case_info = load_yaml_files(filepath)
    #判断是否有ddts 的用例
    for caseinfo in yaml_case_info:
        dddts = caseinfo.get("ddts",[])
        if len(dddts)>0:
            caseinfo.pop("ddts")
        #测试用例标题的生成
        if len(dddts)==0:
            casename = caseinfo.get("desc",uuid.uuid4().__str__())
            caseinfo.update({"_case_name":casename})
            case_name.append(casename)
            case_info.append(caseinfo)
        else:
            for ddts in dddts:
                #测试用例
                new_case = copy.deepcopy(caseinfo)
                context = new_case.get('context',{})
                ddts.update(context)
                new_case.update({"context":ddts})
                case_info.append(new_case)
                #生成测试用例标题
                casename = f'{caseinfo.get('desc',uuid.uuid4().__str__())}-{ddts.get("desc",uuid.uuid4().__str__())}'
                new_case.update({"_case_name":casename})
                case_name.append(casename)
    return {
        "case_info":case_info,
        "case_name":case_name
    }

def yaml_fixture_get(filepath):
    yaml_case_parser(filepath)



if __name__ == '__main__':
    a = yaml_case_parser('/Users/huangjiacong/Desktop/ui_appium/examples/miaohui_project/IOS')
    print(f'type:{type(a)}\nvalue:{a}')