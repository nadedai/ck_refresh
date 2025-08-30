import time
from selenium import webdriver
from urllib.parse import unquote
import ck_util
from selenium_util import SeleniumUtil



options = webdriver.ChromeOptions()
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--disable-features=SitePerProcess,IsolateOrigins")
options.add_argument("--disable-site-isolation-trials")
options.add_argument("--disable-web-security")
options.add_argument("--no-xshm")


def get_new_ck(ck):
    ck_txt = None
    ck_dict = ck_util.get_ck_dict(ck)
    browser = webdriver.Chrome(options=options)
    browser.minimize_window()
    browser.implicitly_wait(10)
    browser.get("https://buyertrade.taobao.com/trade/itemlist/list_bought_items.htm")
    browser.delete_all_cookies()

    s_util = SeleniumUtil(browser)
    nick_name = ''
    if 'tracknick' in ck_dict:
        corrected_str = unquote(ck_dict['tracknick'])
        nick_name = corrected_str.encode('latin-1').decode('unicode-escape')
    for k, v in ck_dict.items():
        browser.add_cookie({
            'domain': '.taobao.com',  # 此处xxx.com前，需要带点
            'name': k,
            'value': v,
            'path': '/',
            'expires': None
        })
    script = '''
    Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
    '''
    browser.execute_script(script)
    browser.get("https://buyertrade.taobao.com/trade/itemlist/list_bought_items.htm")
    print("检查滑块验证")
    s_util.captcha_valid()
    print("检查是否登录")
    is_login = s_util.is_login(10)

    if is_login:
        print("登录成功")
        ck_txt = s_util.get_cookie()
    else:
        print("登录失败")
    browser.quit()
    return ck_txt

