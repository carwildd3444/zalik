from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Category, Task


def task_list(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        category_id = request.POST.get('category')

        if title and category_id:
            category = get_object_or_404(Category, id=category_id)
            Task.objects.create(title=title, category=category)

        return redirect('task_list')

    tasks = Task.objects.select_related('category').order_by('-created_at')
    categories = Category.objects.all()

    return render(
        request,
        'todo/task_list.html',
        {
            'tasks': tasks,
            'categories': categories,
        },
    )


@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_done = not task.is_done
    task.save()
    return redirect('task_list')