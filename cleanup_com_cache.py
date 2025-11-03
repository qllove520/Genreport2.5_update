#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
COM组件缓存清理脚本
用于清理Windows COM组件缓存，解决打包后的COM组件问题
"""

import os
import sys
import shutil
import tempfile
import subprocess

def cleanup_com_cache():
    """清理COM组件缓存"""
    print("正在清理COM组件缓存...")
    
    try:
        # 清理Python COM缓存
        cache_dirs = [
            os.path.join(os.path.expanduser("~"), "AppData", "Local", "Temp", "gen_py"),
            os.path.join(os.path.expanduser("~"), "AppData", "Local", "Temp", "pywin32_cache"),
            os.path.join(os.path.expanduser("~"), "AppData", "Local", "Temp", "xlwings_cache"),
        ]
        
        cleaned_count = 0
        for cache_dir in cache_dirs:
            if os.path.exists(cache_dir):
                try:
                    shutil.rmtree(cache_dir)
                    print(f"已清理: {cache_dir}")
                    cleaned_count += 1
                except Exception as e:
                    print(f"清理失败: {cache_dir} - {e}")
        
        # 清理临时文件
        temp_dir = tempfile.gettempdir()
        temp_files = []
        
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                if file.startswith(('gen_py', 'pywin32', 'xlwings')):
                    temp_files.append(os.path.join(root, file))
        
        for temp_file in temp_files[:10]:  # 限制清理数量，避免过多
            try:
                os.remove(temp_file)
                cleaned_count += 1
            except:
                pass
        
        print(f"COM组件缓存清理完成，清理了 {cleaned_count} 个项目")
        return True
        
    except Exception as e:
        print(f"COM组件缓存清理失败: {e}")
        return False

if __name__ == "__main__":
    success = cleanup_com_cache()
    sys.exit(0 if success else 1)
