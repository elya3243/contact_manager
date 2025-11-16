from django.core.serializers import serialize
from rest_framework.response import Response

from .models import Contact
from .serializers import ContactSerializer, CoBrSerializer, MyContactSerializer, ContactsSerializer
from rest_framework import generics, status
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated


class ContactList(generics.ListAPIView):
    permission_classes = [IsAuthenticated]

    model = Contact
    serializer_class = ContactSerializer
    queryset = Contact.objects.all()
    pagination_class = PageNumberPagination
    filter_backends = (DjangoFilterBackend,)
    filterset_fields = {
        'name': ['icontains'],
        'phone': ['icontains'],
        'tags': ['exact'],
        'favorite': ['exact'],
    }


class BirthContactListAPIView(generics.ListAPIView):
    model = Contact
    serializer_class = CoBrSerializer
    queryset = Contact.objects.filter()


class MyContactsView(generics.ListAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = MyContactSerializer
    model = Contact

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user, partial=True)


class ContactsView(APIView):
    def get_object(self, pk):
        return Contact.objects.get(pk=pk)

    def get(self, request, pk):
        contact = self.get_object(pk)
        serializer = ContactsSerializer(contact)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContactsSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            contact = serializer.save()
            return Response(ContactsSerializer(contact).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        contact = self.get_object(pk)
        serializer = ContactsSerializer(contact, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    def delete(self, request, pk):
        contact = self.get_object(pk)
        contact.delete()
        return Response(ContactsSerializer(contact).data, status=status.HTTP_200_OK)
