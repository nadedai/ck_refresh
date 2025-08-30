import threading
import time
from urllib.parse import urlparse

from selenium import webdriver
import ck_util
from selenium_util import SeleniumUtil
from selenium.webdriver.chrome.service import Service

class CkThread(threading.Thread):
    def __init__(self, ck=None, run_type="run_get_new_ck", callback=None):
        super().__init__()
        self.ck = ck
        self.run_type = run_type
        self.result = None
        self.callback = callback
        self.browser = None
        self.chrome_path = './app/Chrome/chrome.exe'
        self.chrome_driver_path = './app/chromedriver/chromedriver.exe'
        self.tb_login_url = 'https://login.taobao.com/member/login.jhtml?redirectURL=http%3A%2F%2Fbuyertrade.taobao.com%2Ftrade%2Fitemlist%2Flist_bought_items.htm'
        self.tb_trade_url = 'https://buyertrade.taobao.com/trade/itemlist/list_bought_items.htm'

    def run(self):
        try:
            if self.run_type == "run_get_new_ck":
                self.result = self.run_get_new_ck()

            elif self.run_type == "run_manager":
                self.result = self.run_manager()

            elif self.run_type == "run_login":
                self.result = self.login()

        except Exception as e:
            print(e)
        if self.callback and self.result is not None:
            self.callback(self.result)  # 传递执行结果给回调函数

    def login(self):
        self.browser = webdriver.Chrome(service=Service(self.chrome_driver_path), options=self.get_opt())
        self.browser.get(self.tb_login_url)
        self.exe_script()
        self.browser.delete_all_cookies()
        while 'buyertrade.taobao.com' not in self.get_domain(self.browser.current_url):
            time.sleep(1)
            print("等待登录")
        s_util = SeleniumUtil(self.browser)
        ck = s_util.get_cookie()
        self.browser.quit()
        return ck

    def get_opt(self):
        options = webdriver.ChromeOptions()
        options.binary_location = self.chrome_path
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-features=SitePerProcess,IsolateOrigins")
        options.add_argument("--disable-site-isolation-trials")
        options.add_argument("--disable-web-security")
        options.add_argument("--no-xshm")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        return options

    def exe_script(self):
        script = '''
          Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
          '''
        self.browser.execute_script(script)

    def ck_login(self, mini=False):
        ck_dict = ck_util.get_ck_dict(self.ck)
        self.browser = webdriver.Chrome(service=Service(self.chrome_driver_path), options=self.get_opt())
        if mini:
            self.browser.minimize_window()
        self.browser.get(self.tb_login_url)
        self.exe_script()
        self.browser.delete_all_cookies()
        for k, v in ck_dict.items():
            self.browser.add_cookie({
                'domain': '.taobao.com',  # 此处xxx.com前，需要带点
                'name': k,
                'value': v,
                'path': '/',
                'expires': None
            })
        self.browser.get(self.tb_trade_url)

    def run_manager(self):
        self.ck_login()
        s_util = SeleniumUtil(self.browser)
        ck = None
        i = 0
        # 检查是否退出
        while True:
            try:
                url = self.browser.current_url
                if 'taobao' in url:
                    ck = s_util.get_cookie()
                time.sleep(1)
                i += 1
                if i >= 10:
                    i = 0
                    if self.callback and ck is not None:
                        self.callback(ck)
            except Exception as e:
                print("浏览器退出")
                self.browser.quit()
                break
        return ck

    def run_get_new_ck(self):
        ck_txt = None
        self.ck_login(mini=True)
        s_util = SeleniumUtil(self.browser)
        print("检查是否登录")
        is_login = s_util.is_login(10)
        if is_login:
            print("登录成功")
            ck_txt = s_util.get_cookie()
        else:
            print("登录失败")
            self.browser.quit()
            return
        print("检查滑块验证")
        s_util.captcha_valid()
        print("滑块验证成功")
        self.browser.quit()
        return ck_txt

    def get_domain(self, url):
        # 如果URL没有协议头，添加http://以便正确解析
        if not urlparse(url).scheme:
            url = 'http://' + url
        parsed = urlparse(url)
        # 提取netloc（包含可能的端口和认证信息）
        netloc = parsed.netloc
        # 去除用户名密码部分（如user:pass@example.com）
        netloc = netloc.split('@')[-1]
        # 去除端口部分（如example.com:8080）
        netloc = netloc.split(':')[0]
        return netloc