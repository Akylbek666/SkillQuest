from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Skill
from .forms import SkillForm

# Create your views here.

@login_required
def skill_list(request):
    skills = Skill.objects.filter(user=request.user)
    return render(request, 'skills/skill_list.html', {'skills': skills})


@login_required
def skill_create(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.user = request.user
            skill.save()
            return redirect('skill_list')
    else:
        form = SkillForm()
    return render(request, 'skills/skill_form.html', {'form': form})