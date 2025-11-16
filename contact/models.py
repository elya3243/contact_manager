from django.db import models
from base.models import Tag
from django.contrib.auth.models import User



class Contact(models.Model):
    owner = models.ForeignKey(User, related_name='contacts', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=11)
    email = models.EmailField(blank=True, null=True)
    note = models.TextField(default="")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    birth_date = models.DateField(blank=True, null=True)
    tags = models.ManyToManyField(Tag, blank=True)
    favorite = models.BooleanField(default=False)

    def __str__(self):
        return self.name