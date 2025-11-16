"""
URL configuration for contact_manager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('contact.urls')),
    path('', include('base.urls')),
    path('', include('account.urls')),
    path('', include('userprofile.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

]
# refresh : eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc1OTkxMjEzNiwiaWF0IjoxNzU5MzA3MzM2LCJqdGkiOiIwNjBjMmViYWQyMzY0MGE4OWU3ZGEyYjUzZWUzYTFlYSIsInVzZXJfaWQiOjJ9.fLb0-KnCxjm02tfdsaCN2liCufUscg-XmcGb-HH9iks
# access: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU5MzEwOTM2LCJpYXQiOjE3NTkzMDczMzYsImp0aSI6IjU4NzNjYmFiZjNhMzRlNTQ5YzQ3ZDk5ZDNlYmNjZmUyIiwidXNlcl9pZCI6Mn0.5ntIvDG0nkhoK54BCAwet02jURb2EduVZVoelyqGdKs
