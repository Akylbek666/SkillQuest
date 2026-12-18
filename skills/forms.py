from django import forms
from .models import Skill


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'category', 'description']
        labels = {
            'name': 'Название',
            'category': 'Категория',
            'description': 'Описание',
        }