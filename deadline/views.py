from django.shortcuts import render, redirect, get_object_or_404
from .models import Deadline
from .forms import DeadLineForm
from .decorators import admin_only

from django.utils import timezone

# Create your views here.
def deadline_list(request):
    # Automatically delete expired deadlines
    Deadline.objects.filter(due_date__lt=timezone.now()).delete()
    
    deadlines = Deadline.objects.all().order_by('due_date')
    return render(request, 'deadlines/deadline_list.html', {'deadlines': deadlines})

# ADMIN DASHBOARD
@admin_only
def admin_deadlines(request):
    deadlines = Deadline.objects.all()
    return render(request, 'deadlines/admin_deadlines.html', {'deadlines': deadlines})

# CREATE
@admin_only
def add_deadline(request):
    if request.method == 'POST':
        form = DeadLineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_deadlines')
    else:
        form = DeadLineForm()
    return render(request, 'deadlines/add_deadline.html', {'form': form})

# UPDATE
@admin_only
def edit_deadline(request, id):
    deadline = get_object_or_404(Deadline, id=id)
    if request.method == 'POST':
        form = DeadLineForm(request.POST, instance=deadline)
        if form.is_valid():
            form.save()
            return redirect('admin_deadlines')
    else:
        form = DeadLineForm(instance=deadline)
    return render(request, 'deadlines/edit_deadline.html', {'form': form})

# DELETE
@admin_only
def delete_deadline(request, id):
    deadline = get_object_or_404(Deadline, id=id)
    if request.method == 'POST':
        deadline.delete()
        return redirect('admin_deadlines')
    return render(request, 'deadlines/delete_deadline.html', {'deadline': deadline})
