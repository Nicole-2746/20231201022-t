#!/usr/bin/env python
"""
测试首页动态数据功能
"""
import os
import sys
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    django.setup()
    
    from apps.posts.models import Post
    from apps.tieba.models import Tieba
    from users.models import User
    
    print("=== 测试首页动态数据功能 ===")
    
    # 检查帖子数据
    posts_count = Post.objects.count()
    print(f"数据库中的帖子数量: {posts_count}")
    
    if posts_count > 0:
        latest_posts = Post.objects.all().order_by('-created_at')[:5]
        print("最新的5个帖子:")
        for i, post in enumerate(latest_posts, 1):
            print(f"{i}. {post.title} (作者: {post.author.username}, 浏览: {post.view_count})")
    else:
        print("没有帖子数据，需要创建测试数据")
    
    # 检查贴吧数据
    tieba_count = Tieba.objects.count()
    print(f"数据库中的贴吧数量: {tieba_count}")
    
    if tieba_count > 0:
        hot_tiebas = Tieba.objects.all().order_by('-member_count')[:5]
        print("热门贴吧:")
        for i, tieba in enumerate(hot_tiebas, 1):
            print(f"{i}. {tieba.name} (成员: {tieba.member_count})")
    else:
        print("没有贴吧数据，需要创建测试数据")
    
    # 检查用户数据
    user_count = User.objects.count()
    print(f"数据库中的用户数量: {user_count}")
    
    print("\n=== 测试完成 ===")
    
except Exception as e:
    print(f"测试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()