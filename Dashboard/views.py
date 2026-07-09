
from django.shortcuts import get_object_or_404, render ,redirect
from requests import request
from .models import Student
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required
from django_daraja.mpesa.core import MpesaClient

# Create your views here.
@login_required
def dashboard(request):
    Students = Student.objects.all()
    return render(request, 'dashboard.html',{'students':Students})

@login_required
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

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('dashboard')

@login_required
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

@login_required
def register(request):
    if request.method == 'POST':
      form = RegisterForm(request.POST)
      if form.is_valid():
        form.save()
        return redirect('dashboard')
    else:
      form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('login')

def mpesa_payment(request):
   if request.method == 'POST':
      try:
         phone = request.POST.get('phone')
         amount = int(request.POST.get('amount'))
         client = MpesaClient()
         account_reference = "Emobilis Tech Institute"
         desc = "School Fees Payment"
         callback_url = "https://darajambili.herokuapp.com/express-payment"
         response = client.stk_push(
            phone,
            amount,
            account_reference,
            desc,
            callback_url
         )
         return render(request, 'payment_form.html')
      except Exception as e:
         return render(request, 'payment_form.html', {'error': str(e)})
   return render(request, 'payment_form.html')
