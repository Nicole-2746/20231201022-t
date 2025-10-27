#!/usr/bin/env python
"""
测试Django环境是否正常工作
"""
import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

try:
    import django
    django.setup()
    print("✓ Django环境设置成功")
    
    # 测试数据库连接
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        print(f"✓ 数据库连接正常: {result}")
    
    # 测试模型导入
    try:
        from apps.posts.models import Post
        print("✓ Post模型导入成功")
        
        # 检查模型字段
        fields = [f.name for f in Post._meta.get_fields()]
        print(f"Post模型字段: {fields}")
        
        if 'tieba' in fields:
            print("✓ tieba字段在模型中存在")
        else:
            print("✗ tieba字段在模型中不存在")
            
    except Exception as e:
        print(f"✗ Post模型导入失败: {e}")
    
    # 测试迁移系统
    try:
        from django.core.management import execute_from_command_line
        print("✓ 迁移系统可用")
    except Exception as e:
        print(f"✗ 迁移系统不可用: {e}")
        
except Exception as e:
    print(f"✗ Django环境设置失败: {e}")
    import traceback
    traceback.print_exc()