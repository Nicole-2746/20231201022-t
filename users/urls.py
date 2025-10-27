from django.urls import path
from . import views

urlpatterns = [
    # API端点
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile/update/', views.update_profile, name='update_profile'),
    
    # 页面路由
    path('register-page/', views.register_page, name='register_page'),
    path('login-page/', views.login_page, name='login_page'),
    path('profile-page/', views.profile_page, name='profile_page'),
]