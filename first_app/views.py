# 

from django.shortcuts import render
from  django.http import HttpResponse
from .models import *
from django.db import connection
from django.db.models import Count, Avg, Max, Min, Sum

# Create your views here.

def student_list(request):
    students = Student.objects.all()
    # for i in students:
    #     print(i.department.name, i.name)

    # std_opt = Student.objects.select_related('department').all()
    # print(std_opt)
    
    # ---- ManyToManyField
    # std_opt1 = Student.objects.prefetch_related('course').all()
    # for student in std_opt1:
    #     print(student.name, [c.title for c in student.course.all()])
    
    # courses = Course.objects.order_by('-id').all()
    # for course in courses:
    #     print(course.id, course.title)
    
    # raw SQL - Fixed table name
    # students = Student.objects.raw("""select * from first_app_student where age > %s""", [1])
    # print(students)
    # for i in students:
    #     print(i.name, i.age)
        
    # with connection.cursor() as cursor:
    #     cursor.execute("""select * from first_app_student""")
    #     rows = cursor.fetchall()
    #     print(rows)
    
    total_student = Student.objects.aggregate(total = Max('id')) #Aggregate
    student_annonate = Student.objects.annotate(student_count = Count('id'))
    
    for i in student_annonate:
        print(i.name, i.age, i.student_count)
    
    print(student_annonate)
    print(total_student)
    
    return render(request, 'student_list.html', {'students': students})