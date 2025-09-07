"""
views.py
Tento soubor obsahuje view funkce nebo třídy, které obsluhují požadavky uživatelů.
Zpracovávají data, která jsou získána z modelů nebo jiných zdrojů, a vrací odpověď
uživateli (např. HTML stránku nebo JSON).
"""

from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import TodoItem
from .forms import TodoItemForm


class TodoListView(ListView):
    model = TodoItem
    template_name = 'todo_app/todo_list.html'


class TodoCreateView(CreateView):
    model = TodoItem
    form_class = TodoItemForm
    template_name = 'todo_app/todo_form.html'
    success_url = reverse_lazy('todo_list')


class TodoUpdateView(UpdateView):
    model = TodoItem
    form_class = TodoItemForm
    template_name = 'todo_app/todo_form.html'
    success_url = reverse_lazy('todo_list')


class TodoDeleteView(DeleteView):
    model = TodoItem
    success_url = reverse_lazy('todo_list')
    template_name = 'todo_app/todo_form.html' # Nepoužije se
