"""
博客应用的视图函数
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.http import Http404
from .models import BlogPost
from .forms import BlogPostForm

def home(request):
    """首页视图，显示所有博客文章"""
    posts = BlogPost.objects.all().order_by('-date_added')
    context = {
        'posts': posts,
        'user': request.user,
    }
    return render(request, 'blogs/home.html', context)

def post_detail(request, pk):
    """博客文章详情视图"""
    post = get_object_or_404(BlogPost, pk=pk)
    context = {
        'post': post,
    }
    return render(request, 'blogs/post_detail.html', context)

def register(request):
    """用户注册视图"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '注册成功！欢迎来到博客系统。')
            return redirect('blogs:home')
    else:
        form = UserCreationForm()
    
    context = {'form': form}
    return render(request, 'blogs/register.html', context)

@login_required
def new_post(request):
    """创建新文章视图（仅限登录用户）"""
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.owner = request.user
            new_post.save()
            messages.success(request, '文章创建成功！')
            return redirect('blogs:home')
    else:
        form = BlogPostForm()
    
    context = {'form': form}
    return render(request, 'blogs/new_post.html', context)

@login_required
def edit_post(request, pk):
    """编辑文章视图（仅限文章作者）"""
    post = get_object_or_404(BlogPost, pk=pk)
    
    # 检查当前用户是否是文章的作者
    if post.owner != request.user:
        raise Http404("您无权编辑此文章。")
    
    if request.method == 'POST':
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, '文章更新成功！')
            return redirect('blogs:post_detail', pk=post.pk)
    else:
        form = BlogPostForm(instance=post)
    
    context = {
        'form': form,
        'post': post,
    }
    return render(request, 'blogs/edit_post.html', context)

@login_required
def my_posts(request):
    """显示当前用户的文章"""
    posts = BlogPost.objects.filter(owner=request.user).order_by('-date_added')
    context = {
        'posts': posts,
    }
    return render(request, 'blogs/my_posts.html', context)