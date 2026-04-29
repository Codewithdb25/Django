from django.contrib import admin
from .models import Task, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'color', 'created_at']

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'category', 'priority', 'status', 'due_date', 'is_overdue']
    list_filter = ['priority', 'status', 'category', 'due_date']
    search_fields = ['title', 'description']
    date_hierarchy = 'due_date'