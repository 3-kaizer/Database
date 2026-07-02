import re

from django.shortcuts import get_object_or_404, render ,redirect
from . models import Student


# Create your views here.
def dashboard(request):
    Students = Student.objects.all()
    return render(request, 'dashboard.html',{'students':Students})

def add_student(request):
    if request.method =="POST":
        name=request.POST.get('name')
        course=request.POST.get('course')
        age=request.POST.get('age')
        email=request.POST.get('email')
        gender=request.POST.get('gender')

        Student.objects.create(
            name = name,
            course = course,
            age = age,
            email= email,
            gender = gender,
        )
        return redirect('dashboard')
    return render(request, 'add_student.html')

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('dashboard')

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.gender = request.POST.get('gender')
        student.save()
        return redirect('dashboard')
    return render(request, 'update_student.html', {'student': student})
