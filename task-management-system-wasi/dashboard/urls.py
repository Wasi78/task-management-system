from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/productivity/', views.api_productivity, name='api_productivity'),
    path('api/workload/', views.api_workload, name='api_workload'),
    path('api/stats/', views.api_stats, name='api_stats'),
]
