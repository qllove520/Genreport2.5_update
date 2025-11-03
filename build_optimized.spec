# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files, collect_submodules
import os

block_cipher = None

# 收集 xlwings 的所有资源文件
xlwings_datas = collect_data_files('xlwings')
xlwings_hiddenimports = collect_submodules('xlwings')

# 自定义核心文件夹
custom_datas = [
    ('config', 'config'),
    ('core', 'core'),
    ('ui', 'ui'),
]

datas = custom_datas + xlwings_datas

hiddenimports = xlwings_hiddenimports + [
    'win32com',
    'win32com.client',
    'win32com.server',
    'pythoncom',
    'pandas',
    'openpyxl',
    'openpyxl.utils',
    'openpyxl.workbook',
    'openpyxl.worksheet',
    'openpyxl.cell',
    'openpyxl.styles',
    'openpyxl.chart',
    'openpyxl.drawing',
    'openpyxl.image',
    'numpy',
    'selenium',
    'selenium.webdriver',
    'selenium.webdriver.edge.service',
    'selenium.webdriver.edge.options',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=['.'],  # 添加当前目录到hook路径
    hooksconfig={},
    runtime_hooks=[],
    excludes=['gen_py'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)


pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='验收测试报告生成工具_V2.3',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # 改为True以便调试
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='Logo.ico',
)