from django.shortcuts import render

from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to Student App Homepage!</h1>")

def student_form(request):
    student_data = None  
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        student_data = {"name": name, "age": age, "email": email}

    return render(request, "student/student_form.html", {"student": student_data})