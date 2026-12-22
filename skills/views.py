from django.contrib import messages
from accounts.models import Profile
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Skill, Goal, Task
from .forms import SkillForm, GoalForm, TaskForm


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
    return render(request, 'skills/skill_form.html', {'form': form, 'title': 'Новый навык'})


@login_required
def skill_detail(request, pk):
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    goals = skill.goal_set.all()
    return render(request, 'skills/skill_detail.html', {'skill': skill, 'goals': goals})


@login_required
def skill_edit(request, pk):
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            return redirect('skill_detail', pk=skill.pk)
    else:
        form = SkillForm(instance=skill)
    return render(request, 'skills/skill_form.html', {'form': form, 'title': 'Изменить навык'})


@login_required
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    if request.method == 'POST':
        skill.delete()
        return redirect('skill_list')
    return render(request, 'skills/skill_confirm_delete.html', {'skill': skill})


@login_required
def goal_create(request, skill_pk):
    skill = get_object_or_404(Skill, pk=skill_pk, user=request.user)
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.skill = skill
            goal.save()
            return redirect('skill_detail', pk=skill.pk)
    else:
        form = GoalForm()
    return render(request, 'skills/skill_form.html', {'form': form, 'title': 'Новая цель'})


@login_required
def goal_detail(request, pk):
    goal = get_object_or_404(Goal, pk=pk, skill__user=request.user)
    tasks = goal.task_set.all()
    return render(request, 'skills/goal_detail.html', {'goal': goal, 'tasks': tasks, 'form': TaskForm()})


@login_required
def task_create(request, goal_pk):
    goal = get_object_or_404(Goal, pk=goal_pk, skill__user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.goal = goal
            task.save()
            goal.update_status()
            messages.success(request, 'Задание добавлено')
        else:
            messages.error(request, 'Проверь задание: XP должен быть от 1 до 50')
    return redirect('goal_detail', pk=goal.pk)


@login_required
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, goal__skill__user=request.user)
    if request.method == 'POST':
        profile, created = Profile.objects.get_or_create(user=request.user)
        old_level = profile.level()
        old_title = profile.title()
        old_coins = profile.coins()

        if task.is_completed:
            task.uncomplete()
            messages.info(request, f'Выполнение отменено. −{task.xp_reward} XP')
        else:
            new_achievements = task.complete()
            messages.success(request, f'✅ Задание выполнено! +{task.xp_reward} XP')
            for a in new_achievements:
                messages.success(request, f'🏅 Новое достижение: {a["icon"]} {a["title"]}')

        task.goal.update_status()

        profile.refresh_from_db()
        if profile.level() > old_level:
            messages.success(request, f'🎉 Новый уровень: {profile.level()}!')


        coins_diff = profile.coins() - old_coins
        if coins_diff > 0:
            messages.success(request, f'🪙 +{coins_diff} монет')
        elif coins_diff < 0:
            messages.info(request, f'🪙 {coins_diff} монет')

            
        if profile.title() != old_title:
            messages.success(request, f'🎖 Новый титул: {profile.title()}')


    return redirect('goal_detail', pk=task.goal.pk)



@login_required
def goal_edit(request, pk):
    goal = get_object_or_404(Goal, pk=pk, skill__user=request.user)
    if request.method == 'POST':
        form = GoalForm(request.POST, instance=goal)
        if form.is_valid():
            form.save()
            messages.success(request, 'Цель изменена')
            return redirect('goal_detail', pk=goal.pk)
    else:
        form = GoalForm(instance=goal)
    return render(request, 'skills/skill_form.html', {'form': form, 'title': 'Изменить цель'})



@login_required
def goal_delete(request, pk):
    goal = get_object_or_404(Goal, pk=pk, skill__user=request.user)
    skill = goal.skill
    if request.method == 'POST':
        goal.delete()
        messages.info(request, 'Цель удалена')
    return redirect('skill_detail', pk=skill.pk)


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, goal__skill__user=request.user)
    goal = task.goal
    if request.method == 'POST':
        task.delete()
        goal.update_status()
        messages.info(request, 'Задание удалено')
    return redirect('goal_detail', pk=goal.pk)