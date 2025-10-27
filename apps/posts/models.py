from django.db import models
from users.models import User

class Post(models.Model):
    title = models.CharField(max_length=255, verbose_name='标题')
    content = models.TextField(verbose_name='内容')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='作者')
    tieba = models.ForeignKey('tieba.Tieba', on_delete=models.SET_NULL, null=True, blank=True, verbose_name='所属贴吧')
    view_count = models.IntegerField(default=0, verbose_name='浏览数')
    like_count = models.IntegerField(default=0, verbose_name='点赞数')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        db_table = 'posts_post'
        verbose_name = '帖子'
        verbose_name_plural = verbose_name
    
    def __str__(self):
        return self.title