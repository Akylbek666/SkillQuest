from .models import Skill, Goal, Task
from django import forms



class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'category', 'description']
        labels = {
            'name': 'Название',
            'category': 'Категория',
            'description': 'Описание',
        }


class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['title', 'description', 'deadline', 'status']
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'deadline': 'Дедлайн',
            'status': 'Статус',
        }
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }


class TaskForm(forms.ModelForm):
    xp_reward = forms.IntegerField(label='XP', min_value=1, max_value=50, initial=10)

    class Meta:
        model = Task
        fields = ['title', 'xp_reward']
        labels = {
            'title': 'Задание',
        }