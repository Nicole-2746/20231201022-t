"""
用户认证中间件
"""

from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect
from django.urls import reverse

class AuthenticationMiddleware(MiddlewareMixin):
    """
    自定义认证中间件
    用于处理用户认证状态和权限控制
    """
    
    def process_request(self, request):
        """
        处理每个请求，检查用户认证状态
        """
        # 排除不需要认证的路径
        public_paths = [
            '/auth/login-page/',
            '/auth/register-page/',
            '/api/auth/login/',
            '/api/auth/register/',
            '/admin/',
            '/static/',
        ]
        
        # 检查当前路径是否需要认证
        path = request.path
        if any(path.startswith(public_path) for public_path in public_paths):
            return None
        
        # 检查用户是否已认证
        if not request.user.is_authenticated:
            # 如果是API请求，返回JSON错误
            if path.startswith('/api/'):
                from django.http import JsonResponse
                return JsonResponse(
                    {'error': '需要登录才能访问'}, 
                    status=401
                )
            else:
                # 重定向到登录页面
                return redirect(reverse('login_page'))
        
        return None
    
    def process_response(self, request, response):
        """
        处理响应，添加认证相关的头信息
        """
        # 添加认证相关的响应头
        if request.user.is_authenticated:
            response['X-User-Authenticated'] = 'true'
            response['X-User-Id'] = str(request.user.id)
        else:
            response['X-User-Authenticated'] = 'false'
        
        return response