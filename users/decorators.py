"""
用户认证装饰器
"""

from functools import wraps
from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import reverse

def login_required_api(view_func):
    """
    API接口登录要求装饰器
    用于保护需要登录才能访问的API接口
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse(
                {'error': '需要登录才能访问此接口'}, 
                status=401
            )
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def staff_required(view_func):
    """
    管理员权限装饰器
    用于保护需要管理员权限才能访问的接口
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse(
                {'error': '需要登录才能访问此接口'}, 
                status=401
            )
        if not request.user.is_staff:
            return JsonResponse(
                {'error': '需要管理员权限才能访问此接口'}, 
                status=403
            )
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def superuser_required(view_func):
    """
    超级管理员权限装饰器
    用于保护需要超级管理员权限才能访问的接口
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse(
                {'error': '需要登录才能访问此接口'}, 
                status=401
            )
        if not request.user.is_superuser:
            return JsonResponse(
                {'error': '需要超级管理员权限才能访问此接口'}, 
                status=403
            )
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def permission_required(permission_codename):
    """
    特定权限装饰器
    用于保护需要特定权限才能访问的接口
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return JsonResponse(
                    {'error': '需要登录才能访问此接口'}, 
                    status=401
                )
            if not request.user.has_perm(permission_codename):
                return JsonResponse(
                    {'error': f'需要{permission_codename}权限才能访问此接口'}, 
                    status=403
                )
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator

def ajax_required(view_func):
    """
    AJAX请求要求装饰器
    用于确保请求是通过AJAX发起的
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse(
                {'error': '此接口仅支持AJAX请求'}, 
                status=400
            )
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def rate_limit(max_requests, window=60):
    """
    请求频率限制装饰器
    用于限制接口的访问频率
    """
    from django.core.cache import cache
    from django.http import JsonResponse
    
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            # 获取用户标识（IP地址或用户ID）
            if request.user.is_authenticated:
                identifier = f"user_{request.user.id}"
            else:
                identifier = f"ip_{request.META.get('REMOTE_ADDR', 'unknown')}"
            
            # 构建缓存键
            cache_key = f"rate_limit_{identifier}_{view_func.__name__}"
            
            # 获取当前请求计数
            current_requests = cache.get(cache_key, 0)
            
            if current_requests >= max_requests:
                return JsonResponse(
                    {'error': f'请求过于频繁，请{window}秒后再试'}, 
                    status=429
                )
            
            # 增加请求计数
            cache.set(cache_key, current_requests + 1, window)
            
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator