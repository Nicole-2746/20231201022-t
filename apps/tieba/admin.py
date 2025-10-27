from django.contrib import admin
from .models import Tieba

@admin.register(Tieba)
class TiebaAdmin(admin.ModelAdmin):
    list_display = ['name', 'creator', 'member_count', 'post_count', 'created_at']
    list_filter = ['created_at', 'creator']
    search_fields = ['name', 'description']
    ordering = ['-created_at']
    
    fieldsets = [
        ('基本信息', {
            'fields': ('name', 'description', 'creator')
        }),
        ('统计信息', {
            'fields': ('member_count', 'post_count'),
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
            obj.creator = request.user
        super().save_model(request, obj, form, change)
    
    def get_queryset(self, request):
        """优化查询，预加载相关对象"""
        return super().get_queryset(request).select_related('creator')