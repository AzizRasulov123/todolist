
from django.shortcuts import render, redirect, get_object_or_404
from .forms import TaskForm
from .models import Task


def index(request):
    if request.user.is_authenticated:
        tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    else:
        tasks = Task.objects.all()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)

            if request.user.is_authenticated:
                task.user = request.user
            task.save()
            return redirect('main:home')
    else:
        form = TaskForm()

    context = {
        'form': form,
        'tasks': tasks
    }
    return render(request, 'main/index.html', context)


def task_remover(request, id):
    task = get_object_or_404(Task,id=id)
    if request.method == 'POST':
        task.delete()
    return redirect('main:home')


def edit_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('main:home')
    else:
        form = TaskForm(instance=task)

    context = {
        'form': form,
        'task': task
    }
    return render(request, 'main/edit_task.html', context)


def search_tasks(request):
    query = request.GET.get('q', '')
    if query:
        tasks = Task.objects.filter(description__iregex=query)
    else:
        tasks = Task.objects.all()

    context = {
        'tasks': tasks,
        'query': query,
    }
    return render(request, 'main/search.html', context)