from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import User
from .decorators import login_required_api, staff_required, rate_limit
import json

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    """用户注册API"""
    if request.method == 'POST':
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email')
        
        if not username or not password:
            return Response(
                {'error': '用户名和密码不能为空'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if User.objects.filter(username=username).exists():
            return Response(
                {'error': '用户名已存在'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )
        
        return Response(
            {'message': '注册成功', 'user_id': user.id},
            status=status.HTTP_201_CREATED
        )

@api_view(['POST'])
@permission_classes([AllowAny])
def user_login(request):
    """用户登录API"""
    if request.method == 'POST':
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(username=username, password=password)
        
        if user is not None:
            login(request, user)
            return Response(
                {'message': '登录成功', 'user_id': user.id},
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                {'error': '用户名或密码错误'},
                status=status.HTTP_400_BAD_REQUEST
            )

@api_view(['POST'])
@login_required_api
def user_logout(request):
    """用户登出API"""
    logout(request)
    return Response({'message': '登出成功'}, status=status.HTTP_200_OK)

@api_view(['GET'])
@login_required_api
def profile(request):
    """获取用户资料API"""
    user = request.user
    return Response({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'avatar': user.avatar.url if user.avatar else None,
        'bio': user.bio
    }, status=status.HTTP_200_OK)

@api_view(['PUT'])
@login_required_api
def update_profile(request):
    """更新用户资料API"""
    user = request.user
    
    if 'email' in request.data:
        user.email = request.data['email']
    if 'bio' in request.data:
        user.bio = request.data['bio']
    
    user.save()
    
    return Response({'message': '资料更新成功'}, status=status.HTTP_200_OK)

# 传统视图函数（用于模板渲染）
def register_page(request):
    """注册页面"""
    return render(request, 'register.html')

def login_page(request):
    """登录页面"""
    return render(request, 'login.html')

@login_required
def profile_page(request):
    """个人资料页面"""
    return render(request, 'profile.html')