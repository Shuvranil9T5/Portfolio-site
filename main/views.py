from django.shortcuts import render
from .models import Project
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect

def home(request):
    return render(request, 'main/home.html')

def projects(request):
    projects = Project.objects.all()
    return render(request, 'main/projects.html', {'projects': projects})

def contact(request):
    return render(request, 'main/contact.html')

def home(request):
    featured_projects = Project.objects.filter(featured=True)
    return render(request, 'main/home.html', {
        'featured_projects': featured_projects
    })
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'main/register.html', {'form': form})