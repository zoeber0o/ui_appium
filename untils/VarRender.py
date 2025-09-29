#字符串模式进行参数渲染
import ast

from jinja2 import Template

from parse.yamlcaseParse import gc

#全局参数渲染
def ReFresh(target,context):
    result = Template(str(target)).render(context)
    return result

#处理字典中\\n还原成\n
def restore_newline(d: dict) -> dict:
    for k, v in d.items():
        if isinstance(v, str) and "\\n" in v:
            d[k] = v.replace("\\n", "\n")
    return d

#将全局参数中的\n处理成\\n
def LineBreakProcessing(setp_value):
    context = gc.show_dic()
    setp_value = ReFresh(setp_value, context)
    if '\n' in setp_value:
        setp_value = setp_value.replace('\n', '\\n')
        setp_value = ast.literal_eval(setp_value)
        setp_value = restore_newline(setp_value)
    else:
        setp_value = ast.literal_eval(setp_value)
        try:
            if setp_value['目标对象'].startswith('{') and setp_value['目标对象'].endswith('}'):
                 setp_value['目标对象'] = ast.literal_eval(setp_value['目标对象'])
        except Exception:
            pass
    return setp_value
