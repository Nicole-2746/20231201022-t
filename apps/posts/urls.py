from django.urls import path
from . import views

urlpatterns = [
    # API 路由
    path('api/posts/', views.post_list, name='post_list_api'),
    path('api/posts/<int:post_id>/', views.post_detail, name='post_detail_api'),
    path('api/posts/<int:post_id>/like/', views.like_post, name='like_post_api'),
    
    # 页面路由
    path('', views.post_list_page, name='post_list'),
    path('create/', views.create_post_page, name='create_post'),
    path('posts/<int:post_id>/', views.post_detail_page, name='post_detail'),
    path('search/', views.search_posts, name='search_posts'),
]