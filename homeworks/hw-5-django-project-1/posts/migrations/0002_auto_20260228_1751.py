from django.db import migrations
from django.contrib.auth.hashers import make_password


def create_mock_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Post = apps.get_model('posts', 'Post')
    Comment = apps.get_model('posts', 'Comment')

    user1 = User.objects.create(username='tim_1', password=make_password('pass123'), email='tim@example.com')
    user2 = User.objects.create(username='tom_2', password=make_password('pass123'), email='tom@example.com')

    post1 = Post.objects.create(author=user1, title='Первый тестовый пост', text='Текст для проверки мок-данных')
    post2 = Post.objects.create(author=user2, title='Второй пост', text='Изучаем Docker')

    Comment.objects.create(author=user2, post=post1, text='Отличная работа!')
    Comment.objects.create(author=user1, post=post2, text='Комментарий 2.')


class Migration(migrations.Migration):
    dependencies = [
        ('posts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_mock_data),
    ]
