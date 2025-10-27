from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    """帖子序列化器"""
    author_username = serializers.CharField(source='author.username', read_only=True)
    
    class Meta:
        model = Post
        fields = [
            'id', 'title', 'content', 'author', 'author_username',
            'view_count', 'like_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'author', 'view_count', 'like_count', 'created_at', 'updated_at']

class PostCreateSerializer(serializers.ModelSerializer):
    """帖子创建序列化器"""
    class Meta:
        model = Post
        fields = ['title', 'content']
        
    def validate_title(self, value):
        """验证标题"""
        if len(value) < 5:
            raise serializers.ValidationError("标题长度不能少于5个字符")
        if len(value) > 100:
            raise serializers.ValidationError("标题长度不能超过100个字符")
        return value
    
    def validate_content(self, value):
        """验证内容"""
        if len(value) < 10:
            raise serializers.ValidationError("内容长度不能少于10个字符")
        return value

class PostUpdateSerializer(serializers.ModelSerializer):
    """帖子更新序列化器"""
    class Meta:
        model = Post
        fields = ['title', 'content']
        
    def validate_title(self, value):
        """验证标题"""
        if len(value) < 5:
            raise serializers.ValidationError("标题长度不能少于5个字符")
        if len(value) > 100:
            raise serializers.ValidationError("标题长度不能超过100个字符")
        return value
    
    def validate_content(self, value):
        """验证内容"""
        if len(value) < 10:
            raise serializers.ValidationError("内容长度不能少于10个字符")
        return value

class PostListSerializer(serializers.ModelSerializer):
    """帖子列表序列化器（简化版）"""
    author_username = serializers.CharField(source='author.username', read_only=True)
    content_preview = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = [
            'id', 'title', 'content_preview', 'author_username',
            'view_count', 'like_count', 'created_at'
        ]
    
    def get_content_preview(self, obj):
        """获取内容预览"""
        if len(obj.content) > 100:
            return obj.content[:100] + '...'
        return obj.content