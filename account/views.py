from rest_framework import generics
from .serializers import UserSerializer
from django.contrib.auth.models import User



class RegisterView(generics.CreateAPIView):
    model = User
    serializer_class = UserSerializer
    queryset = User.objects.all()
