from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'view_count', 'like_count', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['title', 'content']
    ordering = ['-created_at']
    
    fieldsets = [
        ('基本信息', {
            'fields': ('title', 'content', 'author')
        }),
        ('统计信息', {
            'fields': ('view_count', 'like_count'),
            'classes': ('collapse',)
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    ]
    
    readonly_fields = ['created_at', 'updated_at']
    
    def save_model(self, request, obj, form, change):
        """保存模型时的自定义逻辑"""
        if not change:  # 如果是新建
            obj.author = request.user
        super().save_model(request, obj, form, change)