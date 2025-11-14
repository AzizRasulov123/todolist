from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='home'),
    path('remove/<int:id>/', views.task_remover, name='remove-task'),
    path('edit/<int:id>/', views.edit_task, name='edit-task'),
    path('search/', views.search_tasks, name='search'),
]

