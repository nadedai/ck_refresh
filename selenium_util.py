from urllib.parse import urlparse

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class SeleniumUtil:
    def __init__(self, driver: webdriver):
        self.driver: webdriver = driver

    def get_element(self, locator, sec=20) -> WebElement:
        try:
            return WebDriverWait(self.driver, sec, 1).until(EC.visibility_of_element_located(locator))
        except:
            pass

    def get_cookie(self):
        dict_cookies = self.driver.get_cookies()
        ck_txt = ''
        for ck in dict_cookies:
            ck_line = f"{ck['name']}={ck['value']};"
            ck_txt += ck_line
        return ck_txt

    def captcha_valid(self):
        captcha = self.get_element((By.ID, 'baxia-dialog-content'), 3)
        if captcha is not None and captcha.is_displayed():
            print("滑块验证")
            self.driver.maximize_window()
            time.sleep(1)
            self.captcha_valid()

    def get_domain(self):
        url = self.driver.current_url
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

    def is_login(self, time_out=10):
        i = 0
        while 'buyertrade.taobao.com' not in self.get_domain() and i < time_out:
            time.sleep(1)
            i += 1
        return i < time_out
