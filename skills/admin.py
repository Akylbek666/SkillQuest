from django.contrib import admin
from .models import Skill, Goal, Task

# Register your models here.

admin.site.register(Skill)
admin.site.register(Goal)
admin.site.register(Task)