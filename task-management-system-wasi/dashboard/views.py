from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta, date
import calendar

from tasks.models import Task, Project, TimeLog
from django.contrib.auth import get_user_model

User = get_user_model()


@login_required
def index(request):
    user = request.user
    today = timezone.now().date()
    week_start = today - timedelta(days=today.weekday())
    last_week_start = week_start - timedelta(days=7)

    # Stat cards
    tasks_completed = Task.objects.filter(status='done').count()
    tasks_completed_last_week = Task.objects.filter(
        status='done', completed_at__date__lt=week_start,
        completed_at__date__gte=last_week_start
    ).count()
    tasks_this_week = Task.objects.filter(
        status='done', completed_at__date__gte=week_start
    ).count()
    tasks_change = tasks_this_week - tasks_completed_last_week

    hours_logged = TimeLog.objects.aggregate(total=Sum('hours'))['total'] or 0
    hours_this_week = TimeLog.objects.filter(date__gte=week_start).aggregate(total=Sum('hours'))['total'] or 0
    hours_last_week = TimeLog.objects.filter(
        date__gte=last_week_start, date__lt=week_start
    ).aggregate(total=Sum('hours'))['total'] or 0
    hours_change = float(hours_this_week) - float(hours_last_week)

    active_projects = Project.objects.filter(status='active').count()
    active_projects_last_week = Project.objects.filter(
        status='active', created_at__date__lt=week_start
    ).count()

    # Top contributors
    contributors = User.objects.annotate(
        completed=Count('assigned_tasks', filter=Q(assigned_tasks__status='done')),
        logged=Sum('timelogs__hours')
    ).order_by('-completed')[:10]

    context = {
        'tasks_completed': tasks_completed,
        'tasks_change': tasks_change,
        'hours_logged': round(float(hours_logged)),
        'hours_change': round(float(hours_change)),
        'active_projects': active_projects,
        'contributors': contributors,
    }
    return render(request, 'dashboard/index.html', context)


@login_required
def api_productivity(request):
    """Return monthly productivity data for the line chart."""
    today = date.today()
    months = []
    labels = []

    for i in range(6, 0, -1):
        month_date = today.replace(day=1) - timedelta(days=32 * (i - 1))
        month_date = month_date.replace(day=1)
        _, last_day = calendar.monthrange(month_date.year, month_date.month)

        total = Task.objects.filter(
            created_at__year=month_date.year,
            created_at__month=month_date.month
        ).count()
        done = Task.objects.filter(
            status='done',
            completed_at__year=month_date.year,
            completed_at__month=month_date.month
        ).count()

        productivity = round((done / total * 100) if total > 0 else 0, 1)
        months.append(productivity)
        labels.append(month_date.strftime('%b'))

    return JsonResponse({'labels': labels, 'data': months})


@login_required
def api_workload(request):
    """Return workload distribution by category for donut chart."""
    categories = Project.objects.filter(status='active').values('category').annotate(count=Count('id'))
    data = {item['category']: item['count'] for item in categories}

    return JsonResponse({
        'labels': ['Design', 'Development', 'QA', 'Marketing'],
        'data': [
            data.get('design', 0),
            data.get('development', 0),
            data.get('qa', 0),
            data.get('marketing', 0),
        ],
        'total': sum(data.values()),
    })


@login_required
def api_stats(request):
    """Quick stats for dashboard header cards."""
    today = timezone.now().date()
    week_start = today - timedelta(days=today.weekday())

    return JsonResponse({
        'tasks_completed': Task.objects.filter(status='done').count(),
        'hours_logged': float(TimeLog.objects.aggregate(t=Sum('hours'))['t'] or 0),
        'active_projects': Project.objects.filter(status='active').count(),
    })
