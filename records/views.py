from django.shortcuts import render, redirect, get_object_or_404
from .models import StudentInfo
from .forms import StudentInfoForm


def home(request):                              # READ
    data = StudentInfo.objects.all()
    return render(request, 'records/home.html', {'data': data})


def create(request):                            # CREATE
    form = StudentInfoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'records/form.html', {'form': form, 'title': 'Add Student'})


def update(request, pk):                        # UPDATE
    student = get_object_or_404(StudentInfo, pk=pk)
    form = StudentInfoForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'records/form.html', {'form': form, 'title': 'Edit Student'})


def remove(request, pk):                        # DELETE
    student = get_object_or_404(StudentInfo, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('home')
    return render(request, 'records/confirm.html', {'student': student})