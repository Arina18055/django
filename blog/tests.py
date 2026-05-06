from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Post


class BlogPageTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='student',
            password='testpass123',
        )
        Post.objects.create(
            title='Первый пост',
            author=self.user,
            body='Тестовый текст поста.',
        )

    def test_home_page_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_home_page_contains_post(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Первый пост')
        self.assertContains(response, 'Тестовый текст поста.')
