from rest_framework.serializers import ModelSerializer
from .models import *






class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']


class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = ['user', 'title', 'description', 'category']



class RequestSerializer(ModelSerializer):
  class Meta:
    model = Request
    fields = ['id', 'user', 'book', 'description']  



