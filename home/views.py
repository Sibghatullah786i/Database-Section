from django.shortcuts import render
from .models import student, Teacher
from django.db.models import Avg, Sum, Min, Max, Count


def home(request):

    student_data = student.objects.all()

    # average = student_data.aggregate(
    #     Avg('obt_marks')
    # average = student_data.aggregate(
    #         Sum('obt_marks'))
    average = student_data.aggregate(
                Min('obt_marks'))

    return render(request, 'home/home.html', {
        'students': student_data,
        'average': average
    })