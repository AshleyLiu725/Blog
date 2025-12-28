"""
Blog 项目的 URL 配置
"""

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from blogs import views as blogs_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blogs.urls', namespace='blogs')),
    
    # 认证相关的 URL
    path('login/', auth_views.LoginView.as_view(template_name='blogs/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', blogs_views.register, name='register'),
]