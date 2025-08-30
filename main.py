# main.py

# 初始化Eel，指定前端文件存放的目录
# main.py 新增以下代码
import sys
import os
import eel
import tkinter as tk
import ck_thread
from domain.ck_entity import CK
from mapper import ck_mapper
from ck_util import get_name
from domain.R import R

# 判断是否是打包环境
if getattr(sys, 'frozen', False):
    # 打包后路径处理
    current_dir = sys._MEIPASS
else:
    current_dir = os.path.dirname(os.path.abspath(__file__))

# 初始化Eel路径（关键修改！）
eel.init(os.path.join(current_dir, 'web'))
# 初始化屏幕
root = tk.Tk()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.destroy()
window_width = 800
window_height = 600
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2


def init():
    ck_mapper.create_table()

def import_ck(data):
    nick_name = get_name(data)
    if nick_name is None:
        return False
    ck = ck_mapper.findByName(nick_name)
    # 新增
    if ck is None:
        ck = CK(name=nick_name, ck=data)
        return ck_mapper.insert(ck) > 0
    # 更新
    else:
        ck.ck = data
        return ck_mapper.update(ck) > 0

@eel.expose
def import_data(data: str):
    print("import_data", import_data)
    datas = data.replace("\r\n", "\n").split("\n")
    for d in datas:
        import_ck(d)
    return R.ok()

@eel.expose
def list():
    cks = ck_mapper.list()
    return R.ok(cks)


@eel.expose
def delete(id):
    return R.res(ck_mapper.delete(id) > 0)


@eel.expose
def refresh(id):
    ck = ck_mapper.findById(id)
    new_ck = [None]
    thread = ck_thread.CkThread(ck.ck, callback=lambda x: new_ck.__setitem__(0, x))
    thread.start()
    thread.join()
    ck.ck = new_ck[0] if new_ck[0] is not None else ck.ck
    ck.status = 0 if new_ck[0] is not None else 1
    ck_mapper.update(ck)
    is_success = ck.status == 0
    return R.res(is_success, msg="刷新成功" if is_success else "刷新失败")


@eel.expose
def back_manager(id):
    ck = ck_mapper.findById(id)
    thread = ck_thread.CkThread(ck.ck, run_type="run_manager", callback=update_ck)
    thread.start()

@eel.expose
def login():
    thread = ck_thread.CkThread(run_type="run_login", callback=new_ck)
    thread.start()

def update_ck(ck):
    print('update_ck')
    name = get_name(ck)
    ck_entity = None if name is None else ck_mapper.findByName(name)
    if ck_entity is not None:
        ck_entity.ck = ck
        ck_mapper.update(ck_entity)
        eel.updateCK(ck_entity.to_json())

def new_ck(ck):
    print('new_ck')
    name = get_name(ck)
    if name is None:
        return
    ck_entity = ck_mapper.findByName(name)
    if ck_entity is not None:
        ck_entity.ck = ck
        ck_entity.status = 0
        ck_mapper.update(ck_entity)
    else:
        ck_entity = CK(name=name, ck=ck)
        ck_mapper.insert(ck_entity)
    eel.newCK(ck_entity.to_json())

if __name__ == '__main__':
    init()
    op = {
        "mode": "chrome",
        "chrome_path": "./app/Chrome/chrome.exe"
    }
    # 启动应用
    eel.start('index.html',
              mode="custom",
              port=42001,
              cmdline_args=['./app/Chrome/chrome.exe', '--disable-http-cache', '--app=http://localhost:42001/index.html'],
              size=(window_width, window_height),
              position=(x, y))
