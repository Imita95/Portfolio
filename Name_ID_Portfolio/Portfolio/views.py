from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import User, Skill, Project, Experience, Education, Contact
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, 'register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return render(request, 'register.html')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Registration successful! Please login.")
        return redirect('login')
    
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password!")
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def home_view(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    experiences = Experience.objects.order_by('-start_date')
    educations = Education.objects.order_by('-start_date')
    return render(request, 'home.html', {
        'projects': projects,
        'skills': skills,
        'experiences': experiences,
        'educations': educations
    })

def cv_view(request):
    user_info = User.objects.first() # Getting the first user (admin/portfolio owner)
    skills = Skill.objects.all()
    experiences = Experience.objects.order_by('-start_date')
    educations = Education.objects.order_by('-start_date')
    return render(request, 'cv.html', {
        'user_info': user_info,
        'skills': skills,
        'experiences': experiences,
        'educations': educations
    })

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Contact.objects.create(name=name, email=email, subject=subject, message=message)
        messages.success(request, "Your message has been sent!")
        return redirect('home')
    
    return render(request, 'contact.html')

@login_required
def dashboard_view(request):
    if not request.user.is_staff:
        return redirect('home')
    
    # Simple dashboard to see contact messages or stats
    contacts = Contact.objects.all().order_by('-created_at')
    return render(request, 'dashboard.html', {'contacts': contacts})
