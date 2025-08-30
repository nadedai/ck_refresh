import jsonpickle


class R:
    def __init__(self, code, msg, data):
        self.code = code
        self.msg = msg
        self.data = data

    def to_json(self):
        return jsonpickle.encode(self)

    @staticmethod
    def ok(data=None, msg="操作成功"):
        return R(0, msg, data).to_json()

    @staticmethod
    def fail(msg):
        return R(1, msg, None).to_json()

    @staticmethod
    def res(is_success, data=None, msg=None):
        if is_success:
            return R.ok(data,"操作成功" if msg is None else msg)
        return R.fail("操作失败")