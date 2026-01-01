from unicodedata import category

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Post
from .serializers import PostSerializer
from django.shortcuts import get_object_or_404
from django.db.models import Q

# View for http web pages, using JsonResponse and do the parsing, handling response manually
# APIView/ViewSet for apis, using Response provides request parsing, serializers,
# authentication, permissions, and standardized responses,
# which makes it the correct abstraction.
class PostListView(APIView):
    def get(self, request):
        term = request.GET.get('term')
        posts = Post.objects.all()
        if term:
            posts = posts.filter(
                        Q(title__icontains=term) |
                        Q(content__icontains=term) |
                        Q(category__icontains=term)
                        )
        serializer = PostSerializer(instance=posts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PostSerializer(data=request.data)

        if serializer.is_valid():
            # create model(post) instance
            # what it does -> [Post.objects.create(**validated_data)]
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostDetailsView(APIView):
    def get(self, request, post_pk):
        post = get_object_or_404(Post, id=post_pk)
        serializer = PostSerializer(instance=post)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PUT -> all fields require updating
    # PATCH -> partial update
    def put(self, request, post_pk):
        post = get_object_or_404(Post, id=post_pk)
        # instance -> tells DRF: “update this existing object”
        serializer = PostSerializer(instance=post, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, post_pk):
        post = get_object_or_404(Post, id=post_pk)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
