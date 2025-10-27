#!/usr/bin/env python
"""
检查数据库表结构
"""
import os
import sys
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    django.setup()
    
    from django.db import connection
    
    print("=== 检查数据库表结构 ===")
    
    # 检查posts_post表结构
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA table_info(posts_post);")
        columns = cursor.fetchall()
        
        print("posts_post表结构:")
        for col in columns:
            print(f"  列 {col[0]}: {col[1]} ({col[2]})")
    
    # 检查tieba表是否存在
    with connection.cursor() as cursor:
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='tieba_tieba';")
        tieba_table = cursor.fetchone()
        
        if tieba_table:
            print("\ntieba_tieba表存在")
            cursor.execute("PRAGMA table_info(tieba_tieba);")
            tieba_columns = cursor.fetchall()
            
            print("tieba_tieba表结构:")
            for col in tieba_columns:
                print(f"  列 {col[0]}: {col[1]} ({col[2]})")
        else:
            print("\ntieba_tieba表不存在")
    
    # 检查Post模型字段
    from apps.posts.models import Post
    print("\nPost模型字段:")
    for field in Post._meta.fields:
        print(f"  {field.name}: {field.get_internal_type()}")
    
    # 检查是否有tieba字段
    tieba_field = None
    for field in Post._meta.fields:
        if field.name == 'tieba':
            tieba_field = field
            break
    
    if tieba_field:
        print(f"\ntieba字段存在: {tieba_field}")
        print(f"  字段类型: {tieba_field.get_internal_type()}")
        print(f"  关联模型: {tieba_field.related_model}")
    else:
        print("\ntieba字段不存在")
    
except Exception as e:
    print(f"检查过程中出现错误: {e}")
    import traceback
    traceback.print_exc()