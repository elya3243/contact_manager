from .models import Tag
from rest_framework import serializers


class TagSerializer(serializers.ModelSerializer):
    user_count = serializers.IntegerField(source='contact_set.count', read_only=True)
    class Meta:
        model = Tag
        fields = '__all__'