from .models import TodoItem, Category
from .serializers import TodoItemSerializer, CategorySerializer
from rest_framework import viewsets


class TodoItemViewSet(viewsets.ModelViewSet):
    queryset = TodoItem.objects.all()
    serializer_class = TodoItemSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer