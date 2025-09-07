"""
urls.py
Tento soubor definuje směrování (routing) projektu. Určuje, které URL adresy jsou obsluhovány
jakými view funkcemi nebo třídami. V kořenovém souboru urls.py se zahrnují URL adresy
z jednotlivých aplikací.
"""

"""
URL configuration for todo_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from django.views.generic import TemplateView
from todo_app.views import TodoListView, TodoCreateView, TodoUpdateView, TodoDeleteView

from rest_framework.routers import DefaultRouter # TADY
from django.urls import include # TADY 
from todo_app.api_views import TodoItemViewSet, CategoryViewSet # TADY

router = DefaultRouter() # TADY
router.register(r'todos', TodoItemViewSet) # TADY
router.register(r'categories', CategoryViewSet) # TADY

urlpatterns = [
    path('api/', include(router.urls)), # TADY
    path('', TemplateView.as_view(template_name='todo_app/base.html'), name='index'),
    path('todos/', TodoListView.as_view(), name='todo_list'),
    path('todos/create/', TodoCreateView.as_view(), name='todo_create'),
    path('todos/<int:pk>/edit/', TodoUpdateView.as_view(), name='todo_edit'),
    path('todos/<int:pk>/delete/', TodoDeleteView.as_view(), name='todo_delete'),
]
