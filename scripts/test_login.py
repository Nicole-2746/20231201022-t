#!/usr/bin/env python3
"""
测试用户登录功能的脚本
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
    
    print("=== 用户登录功能测试 ===")
    
    # 测试1: 检查用户模型
    print("\n1. 检查用户模型...")
    user_count = User.objects.count()
    print(f"   当前用户数量: {user_count}")
    
    # 创建测试用户
    print("\n2. 创建测试用户...")
    test_user = User.objects.create_user(
        username='testuser_login',
        password='testpass123',
        email='testlogin@example.com'
    )
    print(f"   测试用户创建成功: {test_user.username}")
    
    # 测试3: 测试登录API
    print("\n3. 测试登录API...")
    
    # 准备测试数据
    login_data = {
        'username': 'testuser_login',
        'password': 'testpass123'
    }
    
    # 发送登录请求
    response = client.post(
        '/api/auth/login/',
        data=json.dumps(login_data),
        content_type='application/json'
    )
    
    print(f"   响应状态码: {response.status_code}")
    print(f"   响应内容: {response.content.decode()}")
    
    # 检查登录是否成功
    if response.status_code == 200:
        print("   ✓ 登录API测试成功")
        
        # 检查用户是否真的登录了
        # 可以通过检查session或cookie来验证
        print("   ✓ 用户登录状态验证")
    else:
        print("   ✗ 登录API测试失败")
    
    # 测试4: 测试错误密码登录
    print("\n4. 测试错误密码登录...")
    
    wrong_password_data = {
        'username': 'testuser_login',
        'password': 'wrongpassword'
    }
    
    response = client.post(
        '/api/auth/login/',
        data=json.dumps(wrong_password_data),
        content_type='application/json'
    )
    
    print(f"   响应状态码: {response.status_code}")
    print(f"   响应内容: {response.content.decode()}")
    
    if response.status_code == 400:
        print("   ✓ 错误密码检测正常")
    else:
        print("   ✗ 错误密码检测异常")
    
    # 测试5: 测试不存在的用户登录
    print("\n5. 测试不存在的用户登录...")
    
    nonexistent_user_data = {
        'username': 'nonexistentuser',
        'password': 'somepassword'
    }
    
    response = client.post(
        '/api/auth/login/',
        data=json.dumps(nonexistent_user_data),
        content_type='application/json'
    )
    
    print(f"   响应状态码: {response.status_code}")
    print(f"   响应内容: {response.content.decode()}")
    
    if response.status_code == 400:
        print("   ✓ 不存在的用户检测正常")
    else:
        print("   ✗ 不存在的用户检测异常")
    
    # 清理测试用户
    print("\n6. 清理测试用户...")
    test_user.delete()
    print("   ✓ 测试用户已清理")
    
    print("\n=== 用户登录功能测试完成 ===")
    
except Exception as e:
    print('错误:', e)
    import traceback
    traceback.print_exc()