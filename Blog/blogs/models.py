"""
博客应用的模型定义
"""

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse

class BlogPost(models.Model):
    """博客文章模型"""
    title = models.CharField(max_length=200, verbose_name="标题")
    text = models.TextField(verbose_name="内容")
    date_added = models.DateTimeField(default=timezone.now, verbose_name="发布日期")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="作者")
    
    class Meta:
        verbose_name = "博客文章"
        verbose_name_plural = "博客文章"
        ordering = ['-date_added']  # 按日期降序排列
    
    def __str__(self):
        """返回字符串表示"""
        return self.title
    
    def get_absolute_url(self):
        """获取文章的绝对URL"""
        return reverse('blogs:post_detail', kwargs={'pk': self.pk})