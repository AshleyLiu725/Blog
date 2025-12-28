from django.test import TestCase
from django.contrib.auth.models import User
from .models import BlogPost

class BlogPostModelTest(TestCase):
    """测试博客文章模型"""
    
    def setUp(self):
        """创建测试数据"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_create_post(self):
        """测试创建博客文章"""
        post = BlogPost.objects.create(
            title='测试标题',
            text='测试内容',
            owner=self.user
        )
        self.assertEqual(post.title, '测试标题')
        self.assertEqual(post.owner.username, 'testuser')