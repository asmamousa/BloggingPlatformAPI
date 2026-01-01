from django.urls import path
from .views import PostListView, PostDetailsView

urlpatterns = [
    path('posts/',  PostListView.as_view(), name='post_list'),
    path('posts/<int:post_pk>/', PostDetailsView.as_view(), name='post_detail'),
]