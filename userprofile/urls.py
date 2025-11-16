from django.urls import path
from userprofile.views import ProfileRetrieveAPIView, ChangePasswordView

urlpatterns = [
    path('profile/', ProfileRetrieveAPIView.as_view()),
    path('change-password/', ChangePasswordView.as_view()),
]