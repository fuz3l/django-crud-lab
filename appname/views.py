from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student
import csv


def home(request):

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        joining_date = request.POST.get('joining_date')
        photo = request.FILES.get('photo')

        if name and email and age and joining_date:
            Student.objects.create(
                name=name,
                email=email,
                age=int(age),
                joining_date=joining_date,
                photo=photo
            )

    students = Student.objects.all()
    return render(request, "home.html", {"students": students})


def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.joining_date = request.POST.get('joining_date')

        if request.FILES.get('photo'):
            student.photo = request.FILES.get('photo')

        student.save()

        return redirect('/')

    return render(request, "update.html", {"student": student})


def delete_student(request, id):

    student = Student.objects.get(id=id)
    student.delete()

    return redirect('/')


def export_students(request):

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'

    writer = csv.writer(response)

    writer.writerow(['Name', 'Email', 'Age', 'Joining Date'])

    students = Student.objects.all()

    for student in students:
        writer.writerow([
            student.name,
            student.email,
            student.age,
            student.joining_date
        ])

    return response