from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from .models import Post
from users.models import User

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def post_list(request):
    """帖子列表API - 获取所有帖子或创建新帖子"""
    if request.method == 'GET':
        posts = Post.objects.all().order_by('-created_at')
        data = []
        for post in posts:
            data.append({
                'id': post.id,
                'title': post.title,
                'content': post.content[:100] + '...' if len(post.content) > 100 else post.content,
                'author': post.author.username,
                'view_count': post.view_count,
                'like_count': post.like_count,
                'created_at': post.created_at,
            })
        return Response(data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        title = request.data.get('title')
        content = request.data.get('content')
        
        if not title or not content:
            return Response(
                {'error': '标题和内容不能为空'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        post = Post.objects.create(
            title=title,
            content=content,
            author=request.user
        )
        
        return Response({
            'message': '帖子创建成功',
            'post_id': post.id
        }, status=status.HTTP_201_CREATED)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticatedOrReadOnly])
def post_detail(request, post_id):
    """帖子详情API - 获取、更新或删除单个帖子"""
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'GET':
        # 增加浏览数
        post.view_count += 1
        post.save()
        
        data = {
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': post.author.username,
            'view_count': post.view_count,
            'like_count': post.like_count,
            'created_at': post.created_at,
            'updated_at': post.updated_at,
        }
        return Response(data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        # 检查权限
        if post.author != request.user:
            return Response(
                {'error': '无权修改此帖子'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        title = request.data.get('title', post.title)
        content = request.data.get('content', post.content)
        
        post.title = title
        post.content = content
        post.save()
        
        return Response({'message': '帖子更新成功'}, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        # 检查权限
        if post.author != request.user:
            return Response(
                {'error': '无权删除此帖子'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        post.delete()
        return Response({'message': '帖子删除成功'}, status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def like_post(request, post_id):
    """点赞帖子API"""
    post = get_object_or_404(Post, id=post_id)
    
    # 这里可以添加更复杂的点赞逻辑，比如防止重复点赞
    post.like_count += 1
    post.save()
    
    return Response({
        'message': '点赞成功',
        'like_count': post.like_count
    }, status=status.HTTP_200_OK)

# 传统视图函数（用于模板渲染）
def post_list_page(request):
    """帖子列表页面（首页）"""
    # 从数据库获取最新的帖子
    posts = Post.objects.all().order_by('-created_at')[:10]  # 获取最新的10个帖子
    
    # 获取热门贴吧（按成员数排序）
    try:
        from apps.tieba.models import Tieba
        hot_tiebas = Tieba.objects.all().order_by('-member_count')[:5]
    except ImportError:
        # 如果贴吧模型不可用，使用静态数据
        hot_tiebas = [
            {'name': '李毅吧', 'member_count': 1500},
            {'name': '英雄联盟吧', 'member_count': 1200},
            {'name': '考研吧', 'member_count': 900},
            {'name': '电影吧', 'member_count': 800},
            {'name': '美食吧', 'member_count': 700},
        ]
    
    # 获取今日热帖（按浏览数排序）
    hot_posts = Post.objects.all().order_by('-view_count')[:5]
    
    context = {
        'posts': posts,
        'hot_tiebas': hot_tiebas,
        'hot_posts': hot_posts,
    }
    
    return render(request, 'index.html', context)

@login_required
def create_post_page(request):
    """创建帖子页面"""
    return render(request, 'create_post.html')

def post_detail_page(request, post_id):
    """帖子详情页面"""
    # 获取帖子详情，如果不存在则返回404
    post = get_object_or_404(Post, id=post_id)
    
    # 增加浏览数
    post.view_count += 1
    post.save()
    
    # 获取帖子的贴吧信息
    tieba_name = "未知贴吧"
    if post.tieba:
        tieba_name = post.tieba.name
    
    context = {
        'post': post,
        'tieba_name': tieba_name,
        'post_id': post_id,
    }
    
    return render(request, 'post_detail.html', context)

@login_required
def search_posts(request):
    """搜索帖子页面"""
    query = request.GET.get('q', '')
    return render(request, 'search.html', {'query': query})