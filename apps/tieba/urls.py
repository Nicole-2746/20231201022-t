from django.urls import path
from . import views

urlpatterns = [
    # API 路由
    path('api/tiebas/', views.tieba_list, name='tieba_list_api'),
    path('api/tiebas/<int:tieba_id>/', views.tieba_detail, name='tieba_detail_api'),
    path('api/tiebas/<int:tieba_id>/join/', views.join_tieba, name='join_tieba_api'),
    path('api/tiebas/<int:tieba_id>/leave/', views.leave_tieba, name='leave_tieba_api'),
    path('api/tiebas/<int:tieba_id>/posts/', views.tieba_posts, name='tieba_posts_api'),
    
    # 页面路由
    path('', views.tieba_list_page, name='tieba_list'),
    path('create/', views.create_tieba_page, name='create_tieba'),
    path('tiebas/<int:tieba_id>/', views.tieba_detail_page, name='tieba_detail'),
    path('tiebas/<int:tieba_id>/posts/', views.tieba_posts_page, name='tieba_posts'),
]