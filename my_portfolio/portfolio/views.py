from django.shortcuts import render, redirect
from .models import Profile, Education, Skill, Project, Experience, ContactMessage

def home(request):
    profile = Profile.objects.first()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experiences = Experience.objects.all()
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        return redirect('/')
    return render(request, 'portfolio/home.html', {
        'profile': profile,
        'educations': educations,
        'skills': skills,
        'projects': projects,
        'experiences': experiences,
    })