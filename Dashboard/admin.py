from django.contrib import admin

import Dashboard
from Dashboard.models import Student, Exam

# Register your models here.
admin.site.register(Student)
admin.site.register(Exam)
