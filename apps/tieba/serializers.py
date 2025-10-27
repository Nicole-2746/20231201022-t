from rest_framework import serializers
from .models import Tieba

class TiebaSerializer(serializers.ModelSerializer):
    """贴吧序列化器"""
    creator_username = serializers.CharField(source='creator.username', read_only=True)
    
    class Meta:
        model = Tieba
        fields = [
            'id', 'name', 'description', 'creator', 'creator_username',
            'member_count', 'post_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'creator', 'member_count', 'post_count', 'created_at', 'updated_at']

class TiebaCreateSerializer(serializers.ModelSerializer):
    """贴吧创建序列化器"""
    class Meta:
        model = Tieba
        fields = ['name', 'description']
        
    def validate_name(self, value):
        """验证贴吧名称"""
        if len(value) < 2:
            raise serializers.ValidationError("贴吧名称长度不能少于2个字符")
        if len(value) > 20:
            raise serializers.ValidationError("贴吧名称长度不能超过20个字符")
        
        # 检查名称是否已存在
        if Tieba.objects.filter(name=value).exists():
            raise serializers.ValidationError("贴吧名称已存在")
        
        return value
    
    def validate_description(self, value):
        """验证贴吧描述"""
        if value and len(value) > 200:
            raise serializers.ValidationError("贴吧描述长度不能超过200个字符")
        return value

class TiebaUpdateSerializer(serializers.ModelSerializer):
    """贴吧更新序列化器"""
    class Meta:
        model = Tieba
        fields = ['name', 'description']
        
    def validate_name(self, value):
        """验证贴吧名称"""
        if len(value) < 2:
            raise serializers.ValidationError("贴吧名称长度不能少于2个字符")
        if len(value) > 20:
            raise serializers.ValidationError("贴吧名称长度不能超过20个字符")
        
        # 检查名称是否与其他贴吧冲突（排除当前贴吧）
        if self.instance and Tieba.objects.filter(name=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("贴吧名称已存在")
        
        return value
    
    def validate_description(self, value):
        """验证贴吧描述"""
        if value and len(value) > 200:
            raise serializers.ValidationError("贴吧描述长度不能超过200个字符")
        return value

class TiebaListSerializer(serializers.ModelSerializer):
    """贴吧列表序列化器（简化版）"""
    creator_username = serializers.CharField(source='creator.username', read_only=True)
    
    class Meta:
        model = Tieba
        fields = [
            'id', 'name', 'description', 'creator_username',
            'member_count', 'post_count', 'created_at'
        ]

class TiebaMemberSerializer(serializers.Serializer):
    """贴吧成员序列化器"""
    username = serializers.CharField(source='user.username')
    joined_at = serializers.DateTimeField()

class TiebaStatsSerializer(serializers.Serializer):
    """贴吧统计序列化器"""
    total_members = serializers.IntegerField()
    total_posts = serializers.IntegerField()
    active_members = serializers.IntegerField()
    daily_posts = serializers.IntegerField()