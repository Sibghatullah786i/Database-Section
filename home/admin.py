from django.contrib import admin
from .models import student,Teacher

# Register your models here.
@admin.register(student)
class studentAdmin(admin.ModelAdmin):
    model=student
    fields=['name','age','city','email','total_marks','obt_marks']
    list_display = ("name", "age", "city", "email",'total_marks', "obt_marks")

    
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    model=Teacher
    fields=['name','age','city','department']
    list_display=['name','age','city','department']
