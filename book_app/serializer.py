from  rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            'title',
            'isbn',
            'published_date',
            'category',
            'publisher',
            'authors',
            'price',
            'quantity',
        ]

