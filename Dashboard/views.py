from django.shortcuts import render,redirect,get_object_or_404
from Dashboard.models import Student
# Create your views here.
def Dashboard(request):
    students = Student.objects.all()
    return render(request, 'Dashboard.html',{'students' : students})
def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        course = request.POST.get('course')
        age = request.POST.get('age')
        email = request.POST.get('email')
        gender = request.POST.get(default='gender')

        Student.objects.create(
            name=name,
            course=course,
            age=age,
            email=email,
            gender=gender)
        return redirect('Dashboard')
        return redirect('dashboard')
    return render(request, 'add_student.html')




def update_student(request,id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.gender = request.POST.get('gender')
        student.save()
        return redirect('Dashboard')
    return render(request, 'update_student.html',{'student' : student})
