"""
博客应用的管理员配置
"""

from django.contrib import admin
from .models import BlogPost

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    """博客文章管理界面配置"""
    list_display = ['title', 'owner', 'date_added']
    list_filter = ['date_added', 'owner']
    search_fields = ['title', 'text']
    date_hierarchy = 'date_added'
    
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'owner')
        }),
        ('内容', {
            'fields': ('text',)
        }),
        ('日期信息', {
            'fields': ('date_added',),
            'classes': ('collapse',)
        }),
    )