"""
博客应用的 URL 配置
"""

from django.urls import path
from . import views

app_name = 'blogs'

urlpatterns = [
    # 公开页面
    path('', views.home, name='home'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    
    # 需要认证的页面
    path('new/', views.new_post, name='new_post'),
    path('edit/<int:pk>/', views.edit_post, name='edit_post'),
    path('my-posts/', views.my_posts, name='my_posts'),
]