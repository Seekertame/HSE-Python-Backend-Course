from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.db.models import Count
from rest_framework import permissions
from .permissions import IsAuthorOrReadOnly
from .models import Post, Comment
from .serializers import UserSerializer, PostSerializer, CommentSerializer, PostLightweightSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    # Кастомный метод: получение легковесных данных
    @action(detail=False, methods=['get'])
    def lightweight(self, request):
        posts = Post.objects.only('id', 'title', 'author_id')
        serializer = PostLightweightSerializer(posts, many=True)
        return Response(serializer.data)

    # Кастомный метод: агрегированные данные
    @action(detail=False, methods=['get'])
    def top_commented(self, request):
        posts = Post.objects.annotate(comment_count=Count('comments')).order_by('-comment_count')[:5]
        data = [{'id': p.id, 'title': p.title, 'comment_count': p.comment_count} for p in posts]
        return Response(data)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
