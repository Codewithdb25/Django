from django.urls import path
from . import views

app_name = 'tasks'  # Namespace for URLs

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Task CRUD
    path('task/new/', views.task_create, name='task_create'),
    path('task/<int:pk>/edit/', views.task_update, name='task_update'),
    path('task/<int:pk>/toggle/', views.task_toggle_status, name='task_toggle'),
    path('task/<int:pk>/delete/', views.task_delete, name='task_delete'),
]