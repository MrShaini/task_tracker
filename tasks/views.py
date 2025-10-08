
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.views.generic.detail import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from tasks import models
from tasks import forms




class TasksListView(ListView):
    model = models.Task
    context_object_name = 'tasks'
    template_name = 'tasks/tasks_list.html'
    ordering = ['-created_at']

class TasksDetailView(DetailView):
    model = models.Task
    context_object_name = 'task'
    template_name = 'tasks/tasks_detail.html'

class TasksCreateView(LoginRequiredMixin, CreateView):
    model = models.Task
    template_name = 'tasks/tasks_create.html'
    form_class = forms.TaskForm
    success_url = reverse_lazy('tasks-list')
    
class TasksUpdateView(LoginRequiredMixin, UpdateView):
    model = models.Task
    form_class = forms.TaskForm
    template_name = 'tasks/tasks_update.html'
    success_url = reverse_lazy('tasks-list')

class TasksDetaiView(DetailView):
    model = models.Task
    context_object_name = 'task'
    template_name = 'tasks/tasks_detail.html'

class TasksDeleteView(LoginRequiredMixin, DeleteView):
    model = models.Task
    template_name = 'tasks/tasks_delete.html'
    success_url = reverse_lazy('tasks-list')

    