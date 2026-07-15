from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .models import Post, Comment
from .serializers import (
    PostListSerializer,
    PostDetailSerializer,
    PostValidateSerializer,
    CommentListSerializer,
    CommentDetailSerializer,
    CommentValidateSerializer,
)

class PostListCreateAPIView(ListCreateAPIView):
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Post.objects.all()
        return Post.objects.filter(is_published=True)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PostListSerializer
        return PostValidateSerializer

    def create(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(status=status.HTTP_401_UNAUTHORIZED)
        serializer = PostValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        post = Post.objects.create(
            author=request.user,
            title=serializer.validated_data['title'],
            body=serializer.validated_data['body'],
            is_published=serializer.validated_data.get('is_published', False),
        )
        return Response(data=PostDetailSerializer(post).data, status=status.HTTP_201_CREATED)

class PostDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.select_related('author').all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PostDetailSerializer
        return PostValidateSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        if not instance.is_published and not request.user.is_authenticated:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(data=PostDetailSerializer(instance).data)

    def update(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(status=status.HTTP_401_UNAUTHORIZED)
        instance = self.get_object()
        if instance.author != request.user:
            return Response(data={'error': 'You are not the author of this post.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = PostValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance.title = serializer.validated_data['title']
        instance.body = serializer.validated_data['body']
        instance.is_published = serializer.validated_data.get('is_published', instance.is_published)
        instance.save()
        return Response(data=PostDetailSerializer(instance).data, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(status=status.HTTP_401_UNAUTHORIZED)
        instance = self.get_object()
        if instance.author != request.user:
            return Response(data={'error': 'You are not the author of this post.'}, status=status.HTTP_403_FORBIDDEN)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class CommentListCreateAPIView(ListCreateAPIView):
    def get_queryset(self):
        return Comment.objects.filter(post_id=self.kwargs['id'])

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CommentListSerializer
        return CommentValidateSerializer

    def create(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(status=status.HTTP_401_UNAUTHORIZED)
        try:
            post = Post.objects.get(id=kwargs['id'])
        except Post.DoesNotExist:
            return Response(data={'error': 'Post not found!'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CommentValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        comment = Comment.objects.create(
            post=post,
            author=request.user,
            body=serializer.validated_data['body'],
        )
        return Response(data=CommentDetailSerializer(comment).data, status=status.HTTP_201_CREATED)
