from django.shortcuts import render
from .models import Program

def course_list(request):
    # Берем только активные программы
    courses = Program.objects.filter(status=Program.Status.ACTIVE)
    return render(request, "courses/course_list.html", {"courses": courses})