from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from skills.models import Skill, Task
from .models import Profile


# Create your views here.

def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    skills_count = Skill.objects.filter(user=request.user).count()
    tasks_done = Task.objects.filter(goal__skill__user=request.user, is_completed=True).count()
    achievements_count = request.user.achievement_set.count()

    return render(request, 'dashboard.html', {
        'profile': profile,
        'skills_count': skills_count,
        'tasks_done': tasks_done,
        'achievements_count': achievements_count,
    })