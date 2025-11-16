from django.urls import path
from .views import ContactList, BirthContactListAPIView, MyContactsView, ContactsView

urlpatterns = [
    path('contacts/', ContactList.as_view(), name='contact-list'),
    path('birth_contact/', BirthContactListAPIView.as_view(), name='birth_contact'),
    path('mycontacts/', MyContactsView.as_view(), name='mycontacts'),
    path('menu/<int:pk>/', ContactsView.as_view(), name='menu'),
    path('list/<int:pk>/', ContactsView.as_view(), name='list'),
    path('post/<int:pk>/', ContactsView.as_view(), name='post'),
    path('update/<int:pk>/', ContactsView.as_view(), name='update'),
    path('delete/<int:pk>/', ContactsView.as_view(), name='delete'),

]
