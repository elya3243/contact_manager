from django.urls import path
from base.views import TagList

urlpatterns = [
    path('tags/', TagList.as_view(), name='tag'),
]