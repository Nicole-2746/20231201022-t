from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from .models import Tieba
from apps.posts.models import Post

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def tieba_list(request):
    """贴吧列表API - 获取所有贴吧或创建新贴吧"""
    if request.method == 'GET':
        tiebas = Tieba.objects.all().order_by('-created_at')
        data = []
        for tieba in tiebas:
            data.append({
                'id': tieba.id,
                'name': tieba.name,
                'description': tieba.description,
                'member_count': tieba.member_count,
                'post_count': tieba.post_count,
                'created_at': tieba.created_at,
            })
        return Response(data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        name = request.data.get('name')
        description = request.data.get('description', '')
        
        if not name:
            return Response(
                {'error': '贴吧名称不能为空'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # 检查贴吧名称是否已存在
        if Tieba.objects.filter(name=name).exists():
            return Response(
                {'error': '贴吧名称已存在'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        tieba = Tieba.objects.create(
            name=name,
            description=description,
            creator=request.user
        )
        
        return Response({
            'message': '贴吧创建成功',
            'tieba_id': tieba.id
        }, status=status.HTTP_201_CREATED)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticatedOrReadOnly])
def tieba_detail(request, tieba_id):
    """贴吧详情API - 获取、更新或删除单个贴吧"""
    tieba = get_object_or_404(Tieba, id=tieba_id)
    
    if request.method == 'GET':
        data = {
            'id': tieba.id,
            'name': tieba.name,
            'description': tieba.description,
            'creator': tieba.creator.username,
            'member_count': tieba.member_count,
            'post_count': tieba.post_count,
            'created_at': tieba.created_at,
            'updated_at': tieba.updated_at,
        }
        return Response(data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        # 检查权限
        if tieba.creator != request.user:
            return Response(
                {'error': '无权修改此贴吧'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        name = request.data.get('name', tieba.name)
        description = request.data.get('description', tieba.description)
        
        # 检查名称是否与其他贴吧冲突
        if name != tieba.name and Tieba.objects.filter(name=name).exists():
            return Response(
                {'error': '贴吧名称已存在'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        tieba.name = name
        tieba.description = description
        tieba.save()
        
        return Response({'message': '贴吧更新成功'}, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        # 检查权限
        if tieba.creator != request.user:
            return Response(
                {'error': '无权删除此贴吧'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        tieba.delete()
        return Response({'message': '贴吧删除成功'}, status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def join_tieba(request, tieba_id):
    """加入贴吧API"""
    tieba = get_object_or_404(Tieba, id=tieba_id)
    
    # 检查是否已经加入
    if request.user in tieba.members.all():
        return Response(
            {'error': '已经加入该贴吧'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # 加入贴吧
    tieba.members.add(request.user)
    tieba.member_count += 1
    tieba.save()
    
    return Response({
        'message': '加入贴吧成功',
        'member_count': tieba.member_count
    }, status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def leave_tieba(request, tieba_id):
    """退出贴吧API"""
    tieba = get_object_or_404(Tieba, id=tieba_id)
    
    # 检查是否已经加入
    if request.user not in tieba.members.all():
        return Response(
            {'error': '未加入该贴吧'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # 退出贴吧
    tieba.members.remove(request.user)
    tieba.member_count -= 1
    tieba.save()
    
    return Response({
        'message': '退出贴吧成功',
        'member_count': tieba.member_count
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def tieba_posts(request, tieba_id):
    """获取贴吧的帖子列表API"""
    tieba = get_object_or_404(Tieba, id=tieba_id)
    posts = Post.objects.filter(tieba=tieba).order_by('-created_at')
    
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

# 传统视图函数（用于模板渲染）
def tieba_list_page(request):
    """贴吧列表页面"""
    return render(request, 'tieba_list.html')

@login_required
def create_tieba_page(request):
    """创建贴吧页面"""
    return render(request, 'create_tieba.html')

def tieba_detail_page(request, tieba_id):
    """贴吧详情页面"""
    return render(request, 'tieba_detail.html', {'tieba_id': tieba_id})

def tieba_posts_page(request, tieba_id):
    """贴吧帖子列表页面"""
    return render(request, 'tieba_posts.html', {'tieba_id': tieba_id})