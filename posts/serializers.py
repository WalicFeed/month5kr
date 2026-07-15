from rest_framework import serializers
from .models import Post, Comment


class PostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = 'id author title created_at is_published'.split()


class PostDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'


class PostValidateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255, min_length=1)
    body = serializers.CharField()
    is_published = serializers.BooleanField(default=False)


class CommentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = 'id author body created_at is_approved'.split()


class CommentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class CommentValidateSerializer(serializers.Serializer):
    body = serializers.CharField()
