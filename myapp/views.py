from django.shortcuts import render, redirect

# Create your views here.
from django.contrib import auth
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Student
from django.shortcuts import get_object_or_404


def index(request):

    search = request.GET.get('search')

    if search:

        students = Student.objects.filter(enrolled_course = search)

    else:

        students = Student.objects.all()

    return render(request, 'index.html', {'students' : students})

def login(request):

    if request.method == "POST":

        un = request.POST['username']
        p1 = request.POST['password']
        user = auth.authenticate(username = un, password = p1)

        if user is not None:
            auth.login(request, user)
            print("Success")
            messages.success(request, f"login successfull! {user.username}")
            return redirect('/')
        else:
            print("fail")
            return redirect('/login/')

    return render(request, 'login.html')

def register(request):

    if request.method == "POST":

        un = request.POST['username']
        fn = request.POST['first_name']
        ln = request.POST['last_name']
        em = request.POST['email']
        p1 = request.POST['password']
        p2 = request.POST['confirm_password']

        if p1 != p2:
            messages.error(request, "password doesn't match")
            return redirect('/register/')
        
        if User.objects.filter(username=un).exists():

            messages.error(request, "username already exists!")
            return redirect("/register/")
        
        if User.objects.filter(email=em).exists():

            messages.error(request, "Email already exists")
            return redirect("/register/")
    
        User.objects.create_user(
            first_name = fn, last_name = ln, email= em ,username= un, password= p1
        )
        messages.success(request, "Userid created successfully")
        return redirect("/login/")

     
    return render(request, 'register.html')


def add_student(request):
    

    if request.method == "POST":
        Student.objects.create(
            name=request.POST["name"],
            age=request.POST["age"],
            email=request.POST["email"],
            enrolled_course=request.POST["enrolled_course"],
        )
        return redirect('/')

        
    return render(request, 'add_student.html')

def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST["name"]
        student.age = request.POST["age"]
        student.email = request.POST["email"]
        student.enrolled_course = request.POST["enrolled_course"]
        student.save()

        return redirect('/')
    
    return render(request, "edit_student.html", {'student' : student})


def delete_student(request, id):

    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')