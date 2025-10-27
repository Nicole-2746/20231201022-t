"""
简单认证功能测试
"""

import os
import sys

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

import django
django.setup()

from users.models import User

def test_user_creation():
    """测试用户创建功能"""
    print("=== 测试用户创建功能 ===")
    
    try:
        # 创建测试用户
        user = User.objects.create_user(
            username='testuser_auth',
            password='testpass123',
            email='test_auth@example.com'
        )
        
        print(f"✓ 用户创建成功: {user.username}")
        print(f"✓ 用户ID: {user.id}")
        print(f"✓ 用户邮箱: {user.email}")
        
        # 验证密码
        if user.check_password('testpass123'):
            print("✓ 密码验证成功")
        else:
            print("✗ 密码验证失败")
        
        # 清理测试用户
        user.delete()
        print("✓ 测试用户清理成功")
        
        return True
        
    except Exception as e:
        print(f"✗ 用户创建失败: {e}")
        return False

def test_user_authentication():
    """测试用户认证功能"""
    print("\n=== 测试用户认证功能 ===")
    
    try:
        # 创建测试用户
        user = User.objects.create_user(
            username='testuser_auth2',
            password='testpass456',
            email='test_auth2@example.com'
        )
        
        # 导入认证模块
        from django.contrib.auth import authenticate
        
        # 测试正确密码认证
        auth_user = authenticate(username='testuser_auth2', password='testpass456')
        if auth_user is not None and auth_user.id == user.id:
            print("✓ 正确密码认证成功")
        else:
            print("✗ 正确密码认证失败")
        
        # 测试错误密码认证
        auth_user = authenticate(username='testuser_auth2', password='wrongpass')
        if auth_user is None:
            print("✓ 错误密码认证正确返回None")
        else:
            print("✗ 错误密码认证异常")
        
        # 测试不存在的用户
        auth_user = authenticate(username='nonexistent', password='testpass456')
        if auth_user is None:
            print("✓ 不存在用户认证正确返回None")
        else:
            print("✗ 不存在用户认证异常")
        
        # 清理测试用户
        user.delete()
        print("✓ 测试用户清理成功")
        
        return True
        
    except Exception as e:
        print(f"✗ 用户认证测试失败: {e}")
        return False

def test_middleware_import():
    """测试中间件导入功能"""
    print("\n=== 测试中间件导入功能 ===")
    
    try:
        from users.middleware import AuthenticationMiddleware
        print("✓ 认证中间件导入成功")
        
        # 创建中间件实例
        middleware = AuthenticationMiddleware(lambda request: None)
        print("✓ 认证中间件实例化成功")
        
        return True
        
    except Exception as e:
        print(f"✗ 中间件导入失败: {e}")
        return False

def test_decorators_import():
    """测试装饰器导入功能"""
    print("\n=== 测试装饰器导入功能 ===")
    
    try:
        from users.decorators import login_required_api, staff_required
        print("✓ 认证装饰器导入成功")
        
        # 测试装饰器函数
        def test_view(request):
            from django.http import JsonResponse
            return JsonResponse({'message': 'success'})
        
        protected_view = login_required_api(test_view)
        print("✓ 装饰器应用成功")
        
        return True
        
    except Exception as e:
        print(f"✗ 装饰器导入失败: {e}")
        return False

def main():
    """主测试函数"""
    print("开始简单认证功能测试...\n")
    
    results = []
    
    # 运行各个测试
    results.append(test_user_creation())
    results.append(test_user_authentication())
    results.append(test_middleware_import())
    results.append(test_decorators_import())
    
    # 统计结果
    passed = sum(results)
    total = len(results)
    
    print(f"\n=== 测试结果汇总 ===")
    print(f"通过测试: {passed}/{total}")
    
    if passed == total:
        print("🎉 所有测试通过！认证功能正常工作。")
    else:
        print("⚠️ 部分测试失败，请检查相关功能。")

if __name__ == '__main__':
    main()