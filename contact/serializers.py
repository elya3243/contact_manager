from django.template.context_processors import request
from django.utils.dateformat import DateFormat

from .models import Contact
from rest_framework import serializers
from base.models import Tag
from django.contrib.auth.models import User
from datetime import datetime, timedelta, date


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username']


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['name']


class ContactSerializer(serializers.ModelSerializer):
    tags = TagSerializer(read_only=True, many=True)
    owner = UserSerializer(read_only=True)

    class Meta:
        model = Contact
        fields = '__all__'


class CoBrSerializer(serializers.ModelSerializer):
    tags = TagSerializer(read_only=True, many=True)
    owner = UserSerializer(read_only=True)
    next_birthday = serializers.SerializerMethodField()

    class Meta:
        model = Contact
        fields = '__all__'

    def get_next_birthday(self, obj):
        today = datetime.today()
        next_birthday = date(today.year, obj.birth_date.month, obj.birth_date.day)

        if next_birthday < today.date():
            next_birthday = date(today.year + 1, obj.birth_date.month, obj.birth_date.day)

        return (next_birthday - today.date()).days


class MyContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'


class ContactsSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    owner = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    phone = serializers.CharField()
    email = serializers.EmailField()
    note = serializers.CharField(required=False, allow_blank=True)
    created = serializers.DateTimeField(read_only=True)
    updated = serializers.DateTimeField(read_only=True)
    birth_date = serializers.DateField()
    tags = serializers.PrimaryKeyRelatedField(many=True, queryset=Tag.objects.all())
    favorite = serializers.BooleanField()

    def create(self, validated_data):
        user = self.context['request'].user
        return Contact.objects.create(owner=user, **validated_data)

    def update(self, instance, validated_data):
        request = self.context.get('request')
        if request and request.user.is_authenticated():
            instance.owner = request.user
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
