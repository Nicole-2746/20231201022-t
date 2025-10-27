"""
测试用户认证中间件和装饰器
"""

import os
import sys
import django
from django.test import RequestFactory
from django.contrib.auth.models import AnonymousUser

# 设置Django环境
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

try:
    django.setup()
except Exception as e:
    print(f"Django设置失败: {e}")
    print("尝试手动配置Django设置...")
    
    # 手动配置Django设置
    from django.conf import settings
    if not settings.configured:
        settings.configure(
            DEBUG=True,
            SECRET_KEY='test-secret-key',
            INSTALLED_APPS=[
                'django.contrib.auth',
                'django.contrib.contenttypes',
                'users',
                'posts',
                'tieba',
            ],
            DATABASES={
                'default': {
                    'ENGINE': 'django.db.backends.sqlite3',
                    'NAME': os.path.join(os.path.dirname(__file__), 'db.sqlite3'),
                }
            },
            USE_TZ=True,
        )
    django.setup()

from users.middleware import AuthenticationMiddleware
from users.decorators import login_required_api, staff_required
from users.models import User

def test_authentication_middleware():
    """测试认证中间件"""
    print("=== 测试认证中间件 ===")
    
    # 创建中间件实例
    middleware = AuthenticationMiddleware(lambda request: None)
    
    # 创建请求工厂
    factory = RequestFactory()
    
    # 测试公共路径（不需要认证）
    print("\n1. 测试公共路径（不需要认证）:")
    request = factory.get('/auth/login-page/')
    request.user = AnonymousUser()
    
    response = middleware.process_request(request)
    if response is None:
        print("✓ 公共路径访问正常（不需要认证）")
    else:
        print("✗ 公共路径访问异常")
    
    # 测试需要认证的路径（未登录用户）
    print("\n2. 测试需要认证的路径（未登录用户）:")
    request = factory.get('/api/profile/')
    request.user = AnonymousUser()
    
    response = middleware.process_request(request)
    if response and response.status_code == 302:  # 重定向到登录页面
        print("✓ 未登录用户被正确重定向到登录页面")
    else:
        print("✗ 未登录用户访问认证路径异常")
    
    # 测试需要认证的API路径（未登录用户）
    print("\n3. 测试需要认证的API路径（未登录用户）:")
    request = factory.get('/api/profile/')
    request.user = AnonymousUser()
    
    response = middleware.process_request(request)
    if response and response.status_code == 401:  # JSON错误响应
        print("✓ API接口返回正确的401错误")
    else:
        print("✗ API接口认证检查异常")
    
    # 测试已登录用户访问认证路径
    print("\n4. 测试已登录用户访问认证路径:")
    try:
        # 创建测试用户
        user = User.objects.create_user(
            username='testuser_middleware',
            password='testpass123',
            email='test@example.com'
        )
        
        request = factory.get('/api/profile/')
        request.user = user
        
        response = middleware.process_request(request)
        if response is None:
            print("✓ 已登录用户可以正常访问认证路径")
        else:
            print("✗ 已登录用户访问认证路径异常")
        
        # 清理测试用户
        user.delete()
        
    except Exception as e:
        print(f"✗ 测试过程中出现异常: {e}")

def test_auth_decorators():
    """测试认证装饰器"""
    print("\n\n=== 测试认证装饰器 ===")
    
    # 创建请求工厂
    factory = RequestFactory()
    
    # 创建测试视图函数
    def test_view(request):
        from django.http import JsonResponse
        return JsonResponse({'message': 'success'})
    
    # 测试login_required_api装饰器
    print("\n1. 测试login_required_api装饰器:")
    
    # 未登录用户
    protected_view = login_required_api(test_view)
    request = factory.get('/api/test/')
    request.user = AnonymousUser()
    
    response = protected_view(request)
    if response.status_code == 401:
        print("✓ login_required_api装饰器正确拦截未登录用户")
    else:
        print("✗ login_required_api装饰器拦截失败")
    
    # 已登录用户
    try:
        user = User.objects.create_user(
            username='testuser_decorator',
            password='testpass123',
            email='test2@example.com'
        )
        
        request = factory.get('/api/test/')
        request.user = user
        
        response = protected_view(request)
        if response.status_code == 200:
            print("✓ login_required_api装饰器允许已登录用户访问")
        else:
            print("✗ login_required_api装饰器错误拦截已登录用户")
        
        # 清理测试用户
        user.delete()
        
    except Exception as e:
        print(f"✗ 测试过程中出现异常: {e}")
    
    # 测试staff_required装饰器
    print("\n2. 测试staff_required装饰器:")
    
    staff_protected_view = staff_required(test_view)
    
    # 普通用户（非管理员）
    try:
        user = User.objects.create_user(
            username='testuser_regular',
            password='testpass123',
            email='test3@example.com'
        )
        
        request = factory.get('/api/admin/')
        request.user = user
        
        response = staff_protected_view(request)
        if response.status_code == 403:
            print("✓ staff_required装饰器正确拦截普通用户")
        else:
            print("✗ staff_required装饰器拦截普通用户失败")
        
        # 管理员用户
        admin_user = User.objects.create_user(
            username='testuser_admin',
            password='testpass123',
            email='test4@example.com',
            is_staff=True
        )
        
        request = factory.get('/api/admin/')
        request.user = admin_user
        
        response = staff_protected_view(request)
        if response.status_code == 200:
            print("✓ staff_required装饰器允许管理员用户访问")
        else:
            print("✗ staff_required装饰器错误拦截管理员用户")
        
        # 清理测试用户
        user.delete()
        admin_user.delete()
        
    except Exception as e:
        print(f"✗ 测试过程中出现异常: {e}")

def test_response_headers():
    """测试响应头添加功能"""
    print("\n\n=== 测试响应头添加功能 ===")
    
    middleware = AuthenticationMiddleware(lambda request: None)
    factory = RequestFactory()
    
    # 创建模拟响应
    from django.http import HttpResponse
    response = HttpResponse('test')
    
    # 测试未登录用户的响应头
    request = factory.get('/')
    request.user = AnonymousUser()
    
    processed_response = middleware.process_response(request, response)
    if processed_response.get('X-User-Authenticated') == 'false':
        print("✓ 未登录用户响应头正确设置")
    else:
        print("✗ 未登录用户响应头设置异常")
    
    # 测试已登录用户的响应头
    try:
        user = User.objects.create_user(
            username='testuser_headers',
            password='testpass123',
            email='test5@example.com'
        )
        
        request = factory.get('/')
        request.user = user
        
        processed_response = middleware.process_response(request, response)
        if (processed_response.get('X-User-Authenticated') == 'true' and 
            processed_response.get('X-User-Id') == str(user.id)):
            print("✓ 已登录用户响应头正确设置")
        else:
            print("✗ 已登录用户响应头设置异常")
        
        # 清理测试用户
        user.delete()
        
    except Exception as e:
        print(f"✗ 测试过程中出现异常: {e}")

if __name__ == '__main__':
    print("开始测试用户认证中间件和装饰器...\n")
    
    try:
        test_authentication_middleware()
        test_auth_decorators()
        test_response_headers()
        
        print("\n=== 测试完成 ===")
        print("所有测试用例执行完毕！")
        
    except Exception as e:
        print(f"\n=== 测试过程中出现异常 ===")
        print(f"错误信息: {e}")
        import traceback
        traceback.print_exc()