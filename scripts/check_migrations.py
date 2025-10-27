#!/usr/bin/env python
"""
检查Django迁移状态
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
    
    print("=== 检查迁移状态 ===")
    
    # 检查数据库表结构
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA table_info(posts_post);")
        columns = cursor.fetchall()
        
        print("posts_post表结构:")
        tieba_column_exists = False
        for col in columns:
            print(f"  列 {col[0]}: {col[1]} ({col[2]})")
            if col[1] == 'tieba_id':
                tieba_column_exists = True
        
        if tieba_column_exists:
            print("✓ tieba_id列已存在")
        else:
            print("✗ tieba_id列不存在")
    
    # 检查django_migrations表
    with connection.cursor() as cursor:
        cursor.execute("SELECT app, name FROM django_migrations WHERE app='posts';")
        posts_migrations = cursor.fetchall()
        
        print(f"\nposts应用已应用的迁移:")
        for app, name in posts_migrations:
            print(f"  {app}: {name}")
        
        # 检查是否有0002_add_tieba_field迁移
        migration_names = [name for app, name in posts_migrations]
        if '0002_add_tieba_field' in migration_names:
            print("✓ 0002_add_tieba_field迁移已应用")
        else:
            print("✗ 0002_add_tieba_field迁移未应用")
    
except Exception as e:
    print(f"检查过程中出现错误: {e}")
    import traceback
    traceback.print_exc()