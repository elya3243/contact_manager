from django.urls import path
from .views import RegisterView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/register/', RegisterView.as_view(), name='register'),

]
# "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc1ODc4OTk3NywiaWF0IjoxNzU4NzAzNTc3LCJqdGkiOiIyOWVmNGUxMjJmY2I0ODJmYjE2OWNmODgxZTQ0NjRjNiIsInVzZXJfaWQiOiIxIn0.2naSbTZT5mzRP0tKabMdkKCU9bbmdfBAclqS31Ah3D8",
#  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU4NzAzODc3LCJpYXQiOjE3NTg3MDM1NzcsImp0aSI6ImY2OWEwMzhmZjNkYjQ0NmY5NTlmODBjY2Y5N2M4MmNhIiwidXNlcl9pZCI6IjEifQ.iNwN7rtSMuZIojcbQUfd3i1GtHIcrITMfzNMnLZuBI4"

