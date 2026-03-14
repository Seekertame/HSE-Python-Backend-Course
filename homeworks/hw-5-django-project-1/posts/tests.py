from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Post, Comment


class PostApiTests(APITestCase):
    def setUp(self):
        Post.objects.all().delete()
        User.objects.all().delete()

        self.user1 = User.objects.create_user(username='testuser1', password='password123')
        self.user2 = User.objects.create_user(username='testuser2', password='password123')

        self.post = Post.objects.create(author=self.user1, title='Тестовый пост', text='Текст')

        self.list_url = '/api/posts/'
        self.detail_url = f'/api/posts/{self.post.id}/'

    def test_get_posts_list(self):
        """Проверка получения списка постов без авторизации (доступно всем)"""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_post_authenticated(self):
        """Проверка создания поста авторизованным пользователем"""
        self.client.force_authenticate(user=self.user1)
        data = {'title': 'Новый пост', 'text': 'Новый текст'}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 2)

    def test_create_post_unauthenticated(self):
        """Аноним не может создать пост"""
        data = {'title': 'Новый пост', 'text': 'Новый текст'}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_post_by_author(self):
        """Автор может удалить свой пост"""
        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Post.objects.count(), 0)

    def test_delete_post_by_not_author(self):
        """Другой пользователь не может удалить чужой пост"""
        self.client.force_authenticate(user=self.user2)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_custom_action_lightweight(self):
        """Проверка кастомного метода lightweight"""
        response = self.client.get(f'{self.list_url}lightweight/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('title', response.data[0])
        self.assertNotIn('text', response.data[0])
