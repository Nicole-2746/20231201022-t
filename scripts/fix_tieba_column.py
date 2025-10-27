#!/usr/bin/env python
"""
直接修复数据库中的tieba_id列问题
"""
import os
import sys
import sqlite3

# 设置Django环境
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

import django
django.setup()

from django.db import connection

def fix_tieba_column():
    """修复posts_post表中的tieba_id列"""
    
    # 检查表结构
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA table_info(posts_post);")
        columns = cursor.fetchall()
        
        # 检查是否已有tieba_id列
        column_names = [col[1] for col in columns]
        
        if 'tieba_id' in column_names:
            print("✓ tieba_id列已存在，无需修复")
            return True
        
        print("✗ tieba_id列不存在，开始修复...")
        
        # 添加tieba_id列
        try:
            cursor.execute("""
                ALTER TABLE posts_post 
                ADD COLUMN tieba_id INTEGER 
                REFERENCES tieba_tieba(id) 
                ON DELETE SET NULL
            """)
            print("✓ 成功添加tieba_id列")
            
            # 检查是否成功添加
            cursor.execute("PRAGMA table_info(posts_post);")
            columns_after = cursor.fetchall()
            column_names_after = [col[1] for col in columns_after]
            
            if 'tieba_id' in column_names_after:
                print("✓ 验证：tieba_id列已成功添加")
                return True
            else:
                print("✗ 验证失败：tieba_id列未成功添加")
                return False
                
        except Exception as e:
            print(f"✗ 添加tieba_id列失败: {e}")
            return False

def update_existing_posts():
    """为现有帖子分配贴吧"""
    
    from apps.posts.models import Post
    from apps.tieba.models import Tieba
    
    try:
        # 获取所有帖子和贴吧
        posts = Post.objects.all()
        tiebas = Tieba.objects.all()
        
        if not tiebas.exists():
            print("✗ 没有可用的贴吧")
            return False
        
        print(f"开始为 {posts.count()} 个帖子分配贴吧...")
        
        updated_count = 0
        for post in posts:
            # 如果帖子没有贴吧，随机分配一个
            if post.tieba is None:
                import random
                random_tieba = random.choice(tiebas)
                post.tieba = random_tieba
                post.save()
                updated_count += 1
        
        print(f"✓ 成功为 {updated_count} 个帖子分配了贴吧")
        return True
        
    except Exception as e:
        print(f"✗ 分配贴吧失败: {e}")
        return False

if __name__ == "__main__":
    print("=== 开始修复tieba_id列问题 ===")
    
    # 修复列
    if fix_tieba_column():
        print("\n=== 开始为现有帖子分配贴吧 ===")
        # 为现有帖子分配贴吧
        update_existing_posts()
    
    print("\n=== 修复完成 ===")