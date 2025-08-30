# -*- mode: python -*-
# myapp.spec

block_cipher = None

import sys
import os
from PyInstaller.utils.hooks import collect_data_files

# 应用基本信息
APP_NAME = 'tb_ck_v1.4'  # 自定义程序名称
ICON_PATH = None       # 如需图标，填入 'resources/icon.ico'

# 资源收集配置
eel_data = collect_data_files('eel')
web_data = [
    ('web/*.html', 'web'),
    ('web/*.js', 'web'),
    ('web/*.css', 'web')
]

a = Analysis(
    ['main.py'],  # 主入口文件
    pathex=[os.getcwd()],
    binaries=[],
    datas=eel_data + web_data,  # 关键：合并Eel和前端资源
    hiddenimports=['eel'],      # 必须显式声明
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False
)

# 单文件打包配置
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,    # 启用UPX压缩（需提前安装）
    runtime_tmpdir=None,
    console=False,  # 是否显示控制台：True/False
    disable_windowed_traceback=False,
    icon=ICON_PATH, # 设置程序图标
    uac_admin=False  # 需要管理员权限时设为True
)
