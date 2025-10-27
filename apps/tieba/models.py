from django.db import models
from users.models import User

class Tieba(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='贴吧名称')
    description = models.TextField(verbose_name='贴吧描述')
    avatar = models.ImageField(upload_to='tieba_avatars/', blank=True, null=True, verbose_name='贴吧头像')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='吧主')
    member_count = models.IntegerField(default=0, verbose_name='成员数')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        db_table = 'tieba_tieba'
        verbose_name = '贴吧'
        verbose_name_plural = verbose_name
    
    def __str__(self):
        return self.name