from django.shortcuts import render,redirect,get_object_or_404
from Dashboard.models import Student
# Create your views here.
def Dashboard(request):
    students = Student.objects.all()
    return render(request, 'Dashboard.html',{'students' : students})
def add_student(request):
    if request.method == 'POST':
        image = request.FILES.get('image')
        name = request.POST.get('name')
        course = request.POST.get('course')
        age = request.POST.get('age')
        email = request.POST.get('email')
        # gender = request.POST.get(default='gender')
        # date = request.POST.get('date')

        Student.objects.create(
            image = image,
            name=name,
            course=course,
            age=age,
            email=email)
            # gender=gender)
        return redirect('Dashboard')
        return redirect('dashboard')
    return render(request, 'add_student.html')




def update_student(request,id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        if request.FILES.get('image'):
            student.image = request.FILES.get('image')
        student.name = request.POST.get('name')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        # student.gender = request.POST.get('gender')
        # student.date = request.POST.get('date')
        student.save()
        return redirect('dashboard')
    return render(request, 'update_student.html',{'student' : student})
