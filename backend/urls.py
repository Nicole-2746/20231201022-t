from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('api/auth/', include('users.urls')),
    path('api/posts/', include('apps.posts.urls')),
    path('api/tieba/', include('apps.tieba.urls')),
    # 页面路由
    path('auth/', include('users.urls')),
    path('posts/', include('apps.posts.urls')),
    path('tieba/', include('apps.tieba.urls')),
]