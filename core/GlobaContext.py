#全局变量存储

class g_context(object): #类的继承
    _dic = {} #内部属性，外部不能修改,仅限字典或者列表
    def set_dict(self,key,value):
        self._dic[key] = value

    def set_by_divt(self,dic):
        self._dic.update(dic)

    def get_dic(self,key):
        return self._dic.get(key,None)

    def show_dic(self):
        return self._dic


class Context:
    pass