"""
博客应用的表单定义
"""

from django import forms
from .models import BlogPost

class BlogPostForm(forms.ModelForm):
    """博客文章表单"""
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {
            'title': '标题',
            'text': '内容',
        }
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '请输入文章标题'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': '请输入文章内容'
            }),
        }