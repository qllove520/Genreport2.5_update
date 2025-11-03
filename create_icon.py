#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from PIL import Image


def create_app_icon():
    """从Logo.png创建应用图标"""
    
    logo_path = 'Logo.png'
    ico_path = 'Logo.ico'
    
    if not os.path.exists(logo_path):
        print(f"❌ 错误: 找不到Logo.png文件")
        return False
    
    try:
        # 打开PNG图片
        img = Image.open(logo_path)
        
        # 转换为RGBA模式（支持透明度）
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
        
        # 创建多个尺寸的图标（Windows推荐）
        sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        
        # 保存为ICO文件
        img.save(ico_path, format='ICO', sizes=sizes)
        
        print(f"✅ 程序图标已创建: {ico_path}")
        print(f"   源文件: {logo_path}")
        print(f"   图标尺寸: {', '.join([f'{w}x{h}' for w, h in sizes])}")
        
        return True
        
    except Exception as e:
        print(f"❌ 创建图标失败: {e}")
        return False


if __name__ == "__main__":
    create_app_icon()