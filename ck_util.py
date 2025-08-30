from urllib.parse import unquote


def get_ck_dict(body):
    if '----' in body:
        body = body.split("----", 2)[1]  # 提取中间部分
    items = body.split(";")
    # 转成字典
    cookie_dict = {}
    for item in items:
        item = item.strip()
        if not item:
            continue
        # 分割第一个等号
        if "=" in item:
            k, v = item.split("=", 1)
            cookie_dict[k.strip()] = v.strip()
        else:
            cookie_dict[item] = ""  # 无值的键
    return cookie_dict


def get_name(ck):
    if type(ck) is dict:
        ck_dict = ck
    else:
        ck_dict = get_ck_dict(ck)
    if 'tracknick' in ck_dict:
        corrected_str = unquote(ck_dict['tracknick'])
        return corrected_str.encode('latin-1').decode('unicode-escape')
