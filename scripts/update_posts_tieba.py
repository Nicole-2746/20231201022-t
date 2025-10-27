#!/usr/bin/env python
"""
更新现有帖子的贴吧关联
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
    
    print("=== 更新帖子贴吧关联 ===")
    
    # 获取所有贴吧
    tiebas = list(Tieba.objects.all())
    if not tiebas:
        print("没有找到贴吧数据")
        sys.exit(1)
    
    # 获取所有帖子
    posts = Post.objects.all()
    if not posts:
        print("没有找到帖子数据")
        sys.exit(1)
    
    print(f"找到 {len(posts)} 个帖子")
    print(f"找到 {len(tiebas)} 个贴吧")
    
    # 更新每个帖子的贴吧关联
    updated_count = 0
    for i, post in enumerate(posts):
        if post.tieba is None:
            # 为帖子分配一个贴吧（循环使用可用的贴吧）
            post.tieba = tiebas[i % len(tiebas)]
            post.save()
            updated_count += 1
            print(f"更新帖子 '{post.title}' -> 贴吧 '{post.tieba.name}'")
    
    print(f"\n=== 更新完成 ===")
    print(f"成功更新了 {updated_count} 个帖子的贴吧关联")
    
    # 验证更新结果
    posts_with_tieba = Post.objects.filter(tieba__isnull=False).count()
    posts_without_tieba = Post.objects.filter(tieba__isnull=True).count()
    
    print(f"有贴吧关联的帖子: {posts_with_tieba}")
    print(f"无贴吧关联的帖子: {posts_without_tieba}")
    
except Exception as e:
    print(f"更新过程中出现错误: {e}")
    import traceback
    traceback.print_exc()