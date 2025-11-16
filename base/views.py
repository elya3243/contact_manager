from django_filters.rest_framework import DjangoFilterBackend
from .serializers import TagSerializer
from .models import Tag
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination

class TagList(generics.ListAPIView):
    model = Tag
    serializer_class = TagSerializer
    queryset = Tag.objects.all()
    pagination_class = PageNumberPagination
    filter_backends = (DjangoFilterBackend,)
    filterset_fields = {
        'name':['icontains'],
    }