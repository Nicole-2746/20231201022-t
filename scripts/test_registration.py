#!/usr/bin/env python3
"""
测试用户注册功能的脚本
"""

import os
import sys
import django

# 设置Django环境
sys.path.insert(0, '.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

try:
    django.setup()
    
    # 导入必要的模块
    from django.test import Client
    from django.contrib.auth import get_user_model
    import json
    
    # 获取用户模型
    User = get_user_model()
    
    # 创建测试客户端
    client = Client()
    
    print("=== 用户注册功能测试 ===")
    
    # 测试1: 检查用户模型
    print("\n1. 检查用户模型...")
    user_count = User.objects.count()
    print(f"   当前用户数量: {user_count}")
    
    # 测试2: 测试注册API
    print("\n2. 测试注册API...")
    
    # 准备测试数据
    test_data = {
        'username': 'testuser123',
        'password': 'testpass123',
        'email': 'test@example.com'
    }
    
    # 发送注册请求
    response = client.post(
        '/api/auth/register/',
        data=json.dumps(test_data),
        content_type='application/json'
    )
    
    print(f"   响应状态码: {response.status_code}")
    print(f"   响应内容: {response.content.decode()}")
    
    # 检查注册是否成功
    if response.status_code == 201:
        print("   ✓ 注册API测试成功")
        
        # 验证用户是否真的被创建
        user_exists = User.objects.filter(username='testuser123').exists()
        print(f"   用户创建验证: {user_exists}")
        
        if user_exists:
            # 清理测试用户
            User.objects.filter(username='testuser123').delete()
            print("   ✓ 测试用户已清理")
    else:
        print("   ✗ 注册API测试失败")
    
    # 测试3: 测试重复用户名注册
    print("\n3. 测试重复用户名注册...")
    
    # 先创建一个用户
    User.objects.create_user(
        username='existinguser',
        password='password123',
        email='existing@example.com'
    )
    
    # 尝试用相同用户名注册
    duplicate_data = {
        'username': 'existinguser',
        'password': 'newpassword123',
        'email': 'new@example.com'
    }
    
    response = client.post(
        '/api/auth/register/',
        data=json.dumps(duplicate_data),
        content_type='application/json'
    )
    
    print(f"   响应状态码: {response.status_code}")
    print(f"   响应内容: {response.content.decode()}")
    
    if response.status_code == 400:
        print("   ✓ 重复用户名检测正常")
    else:
        print("   ✗ 重复用户名检测异常")
    
    # 清理测试用户
    User.objects.filter(username='existinguser').delete()
    
    # 测试4: 测试缺少必要字段
    print("\n4. 测试缺少必要字段...")
    
    incomplete_data = {
        'username': 'incompleteuser'
        # 缺少password字段
    }
    
    response = client.post(
        '/api/auth/register/',
        data=json.dumps(incomplete_data),
        content_type='application/json'
    )
    
    print(f"   响应状态码: {response.status_code}")
    print(f"   响应内容: {response.content.decode()}")
    
    if response.status_code == 400:
        print("   ✓ 字段验证正常")
    else:
        print("   ✗ 字段验证异常")
    
    print("\n=== 测试完成 ===")
    
except Exception as e:
    print(f"测试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()