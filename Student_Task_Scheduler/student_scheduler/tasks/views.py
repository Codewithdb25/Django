from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import date
from .models import Task, Category
from .forms import TaskForm


@login_required
def dashboard(request):
    """Main dashboard with all tasks organized by status/date"""
    tasks = Task.objects.filter(user=request.user).select_related('category').order_by('-created_at')

    # Filter tasks
    overdue_tasks = tasks.filter(
        status__in=['pending', 'in_progress'],
        due_date__lt=timezone.now()
    )
    today_tasks = tasks.filter(
        status__in=['pending', 'in_progress'],
        due_date__date=date.today()
    ).order_by('due_date')
    upcoming_tasks = tasks.filter(
        status__in=['pending', 'in_progress'],
        due_date__gt=timezone.now()
    ).order_by('due_date')[:5]

    context = {
        'overdue_tasks': overdue_tasks,
        'today_tasks': today_tasks,
        'upcoming_tasks': upcoming_tasks,
        'total_tasks': tasks.count(),
        'completed_tasks': tasks.filter(status='completed').count(),
        'pending_tasks': tasks.filter(status='pending').count(),
    }
    return render(request, 'tasks/dashboard.html', context)


@login_required
def task_create(request):
    """Create new task"""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, f'✅ "{task.title}" created successfully!')
            return redirect('dashboard')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Create New Task'})


@login_required
def task_update(request, pk):
    """Edit existing task"""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ "{task.title}" updated!')
            return redirect('dashboard')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': f'Edit "{task.title}"'})


@login_required
def task_toggle_status(request, pk):
    """Toggle task between pending/completed"""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if task.status == 'completed':
        task.status = 'pending'
        task.completed_at = None
        messages.success(request, f'🔄 "{task.title}" marked as pending')
    else:
        task.status = 'completed'
        task.completed_at = timezone.now()
        messages.success(request, f'✅ "{task.title}" completed!')
    task.save()
    return redirect('dashboard')


@login_required
def task_delete(request, pk):
    """Delete task with confirmation"""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task_title = task.title
        task.delete()
        messages.success(request, f'🗑️ "{task_title}" deleted permanently!')
        return redirect('dashboard')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})