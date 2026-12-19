from django.utils import timezone
from accounts.models import Profile
from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('programming', 'Программирование'),
        ('languages', 'Языки'),
        ('design', 'Дизайн'),
        ('business', 'Бизнес'),
        ('other', 'Другое'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Goal(models.Model):
    STATUS_CHOICES = [
        ('active', 'Активная'),
        ('completed', 'Завершена'),
        ('paused', 'На паузе'),
    ]

    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Task(models.Model):
    goal = models.ForeignKey(Goal, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    is_completed = models.BooleanField(default=False)
    xp_reward = models.PositiveIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title


    def complete(self):
        if self.is_completed:
            return
        self.is_completed = True
        self.completed_at = timezone.now()
        self.save()

        profile, created = Profile.objects.get_or_create(user=self.goal.skill.user)
        profile.xp += self.xp_reward
        profile.save()

    def uncomplete(self):
        if not self.is_completed:
            return
        self.is_completed = False
        self.completed_at = None
        self.save()

        profile, created = Profile.objects.get_or_create(user=self.goal.skill.user)
        profile.xp = max(profile.xp - self.xp_reward, 0)
        profile.save()