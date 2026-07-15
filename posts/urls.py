from django.urls import path
from . import views

urlpatterns = [
    path('api/v1/posts/', views.PostListCreateAPIView.as_view()),
    path('api/v1/posts/<int:id>/', views.PostDetailAPIView.as_view()),
    path('api/v1/posts/<int:id>/comments/', views.CommentListCreateAPIView.as_view()),
]
