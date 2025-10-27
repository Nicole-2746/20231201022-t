#!/usr/bin/env python
"""
创建测试数据用于首页功能测试
"""
import os
import sys
import django
from datetime import datetime, timedelta

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    django.setup()
    
    from apps.posts.models import Post
    from apps.tieba.models import Tieba
    from users.models import User
    
    print("=== 创建测试数据 ===")
    
    # 创建测试用户
    print("创建测试用户...")
    test_users = []
    for i in range(1, 6):
        username = f'test_user_{i}'
        email = f'test{i}@example.com'
        
        # 检查用户是否已存在
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(
                username=username,
                email=email,
                password='test123456'
            )
            test_users.append(user)
            print(f"创建用户: {username}")
        else:
            user = User.objects.get(username=username)
            test_users.append(user)
            print(f"用户已存在: {username}")
    
    # 创建测试贴吧
    print("\n创建测试贴吧...")
    test_tiebas = []
    tieba_data = [
        {'name': 'Python吧', 'description': 'Python编程语言讨论区', 'member_count': 1500},
        {'name': 'Django吧', 'description': 'Django Web框架交流', 'member_count': 800},
        {'name': '前端开发吧', 'description': '前端技术讨论', 'member_count': 1200},
        {'name': '考研吧', 'description': '考研学习交流', 'member_count': 2000},
        {'name': '电影吧', 'description': '电影讨论与分享', 'member_count': 1800},
    ]
    
    for data in tieba_data:
        # 检查贴吧是否已存在
        if not Tieba.objects.filter(name=data['name']).exists():
            tieba = Tieba.objects.create(
                name=data['name'],
                description=data['description'],
                owner=test_users[0],
                member_count=data['member_count']
            )
            test_tiebas.append(tieba)
            print(f"创建贴吧: {data['name']}")
        else:
            tieba = Tieba.objects.get(name=data['name'])
            test_tiebas.append(tieba)
            print(f"贴吧已存在: {data['name']}")
    
    # 创建测试帖子
    print("\n创建测试帖子...")
    post_data = [
        {
            'title': 'Django项目开发经验分享',
            'content': '在Django项目开发过程中，我总结了一些经验...',
            'view_count': 150,
            'like_count': 25,
            'hours_ago': 2
        },
        {
            'title': 'Python学习路线推荐',
            'content': '对于初学者来说，Python学习路线应该这样安排...',
            'view_count': 200,
            'like_count': 32,
            'hours_ago': 4
        },
        {
            'title': '前端框架选择指南',
            'content': 'Vue、React、Angular三大框架如何选择？',
            'view_count': 180,
            'like_count': 28,
            'hours_ago': 6
        },
        {
            'title': '考研数学复习经验分享',
            'content': '400+学长在线答疑考研数学复习经验...',
            'view_count': 300,
            'like_count': 45,
            'hours_ago': 8
        },
        {
            'title': '最新电影推荐',
            'content': '最近有哪些值得一看的电影？',
            'view_count': 120,
            'like_count': 18,
            'hours_ago': 10
        },
        {
            'title': 'Django REST Framework使用教程',
            'content': '详细讲解DRF的使用方法和最佳实践...',
            'view_count': 90,
            'like_count': 15,
            'hours_ago': 12
        },
        {
            'title': 'Python数据分析实战',
            'content': '使用Python进行数据分析的完整流程...',
            'view_count': 250,
            'like_count': 38,
            'hours_ago': 14
        },
        {
            'title': '前端面试常见问题汇总',
            'content': '整理了前端面试中常见的问题和答案...',
            'view_count': 400,
            'like_count': 52,
            'hours_ago': 16
        },
        {
            'title': '考研政治复习指南',
            'content': '政治复习方法和重点知识点总结...',
            'view_count': 280,
            'like_count': 35,
            'hours_ago': 18
        },
        {
            'title': '经典电影回顾',
            'content': '那些年我们一起追过的经典电影...',
            'view_count': 180,
            'like_count': 22,
            'hours_ago': 20
        }
    ]
    
    for i, data in enumerate(post_data):
        # 检查帖子是否已存在
        if not Post.objects.filter(title=data['title']).exists():
            # 设置发布时间（模拟不同时间的帖子）
            created_at = datetime.now() - timedelta(hours=data['hours_ago'])
            
            post = Post.objects.create(
                title=data['title'],
                content=data['content'],
                author=test_users[i % len(test_users)],
                tieba=test_tiebas[i % len(test_tiebas)],
                view_count=data['view_count'],
                like_count=data['like_count'],
                created_at=created_at
            )
            print(f"创建帖子: {data['title']}")
        else:
            print(f"帖子已存在: {data['title']}")
    
    print("\n=== 测试数据创建完成 ===")
    print(f"创建了 {len(test_users)} 个用户")
    print(f"创建了 {len(test_tiebas)} 个贴吧")
    print(f"创建了 {len(post_data)} 个帖子")
    
except Exception as e:
    print(f"创建测试数据过程中出现错误: {e}")
    import traceback
    traceback.print_exc()