from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
import json

from .models import Task, Project, Comment, TimeLog
from .forms import TaskForm, ProjectForm, CommentForm, TimeLogForm


@login_required
def task_list(request):
    tasks = Task.objects.filter(
        Q(assigned_to=request.user) | Q(created_by=request.user)
    ).select_related('project', 'assigned_to')

    status_filter   = request.GET.get('status', '')
    priority_filter = request.GET.get('priority', '')
    project_filter  = request.GET.get('project', '')

    if status_filter:
        tasks = tasks.filter(status=status_filter)
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    if project_filter:
        tasks = tasks.filter(project_id=project_filter)

    projects = Project.objects.filter(
        Q(owner=request.user) | Q(members=request.user)
    ).distinct()

    today = timezone.now().date()

    columns = [
        ('To Do',       list(tasks.filter(status='todo')),        'todo',        '#F59E0B'),
        ('In Progress', list(tasks.filter(status='in_progress')), 'in_progress', '#6366F1'),
        ('In Review',   list(tasks.filter(status='review')),      'review',      '#3B82F6'),
        ('Done',        list(tasks.filter(status='done')),        'done',        '#10B981'),
    ]

    context = {
        'tasks': tasks,
        'projects': projects,
        'columns': columns,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
        'project_filter': project_filter,
        'today': today,
    }
    return render(request, 'tasks/task_list.html', context)


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    comment_form = CommentForm()
    timelog_form = TimeLogForm()

    if request.method == 'POST':
        if 'comment_submit' in request.POST:
            comment_form = CommentForm(request.POST)
            if comment_form.is_valid():
                comment = comment_form.save(commit=False)
                comment.task = task
                comment.author = request.user
                comment.save()
                messages.success(request, 'Comment added.')
                return redirect('tasks:detail', pk=pk)

        if 'timelog_submit' in request.POST:
            timelog_form = TimeLogForm(request.POST)
            if timelog_form.is_valid():
                log = timelog_form.save(commit=False)
                log.task = task
                log.user = request.user
                log.save()
                messages.success(request, 'Time logged.')
                return redirect('tasks:detail', pk=pk)

    context = {
        'task': task,
        'comments': task.comments.all(),
        'timelogs': task.timelogs.all(),
        'comment_form': comment_form,
        'timelog_form': timelog_form,
    }
    return render(request, 'tasks/task_detail.html', context)


@login_required
def task_create(request):
    form = TaskForm(request.POST or None, user=request.user)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.created_by = request.user
        task.save()
        messages.success(request, 'Task created successfully.')
        return redirect('tasks:list')
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'New Task'})


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task, user=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Task updated.')
        return redirect('tasks:detail', pk=pk)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Edit Task', 'task': task})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('tasks:list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


@login_required
def task_update_status(request, pk):
    """AJAX endpoint — update task status from kanban drag."""
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        task = get_object_or_404(Task, pk=pk)
        new_status = data.get('status')
        if new_status in dict(Task.STATUS_CHOICES):
            task.status = new_status
            task.save()
            return JsonResponse({'success': True, 'status': task.get_status_display()})
    return JsonResponse({'success': False}, status=400)


@login_required
def project_list(request):
    projects = Project.objects.filter(
        Q(owner=request.user) | Q(members=request.user)
    ).distinct()
    return render(request, 'tasks/project_list.html', {'projects': projects})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    tasks = project.tasks.all()
    context = {
        'project': project,
        'tasks': tasks,
        'todo': tasks.filter(status='todo'),
        'in_progress': tasks.filter(status='in_progress'),
        'review': tasks.filter(status='review'),
        'done': tasks.filter(status='done'),
    }
    return render(request, 'tasks/project_detail.html', context)


@login_required
def project_create(request):
    form = ProjectForm(request.POST or None, user=request.user)
    if request.method == 'POST' and form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        form.save_m2m()
        messages.success(request, 'Project created.')
        return redirect('tasks:project_detail', pk=project.pk)
    return render(request, 'tasks/project_form.html', {'form': form, 'title': 'New Project'})
