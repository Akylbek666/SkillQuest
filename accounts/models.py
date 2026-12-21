from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

TITLES = [
    '🌱 Новичок',
    '📘 Ученик',
    '🧭 Искатель',
    '⭐ Знаток',
    '⚒️ Мастер',
    '🔥 Эксперт',
    '💎 Профи',
    '🦅 Наставник',
    '🏆 Чемпион',
    '⚡ Герой',
    '👑 Легенда',
]




class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='пользователь',
    )
    xp = models.PositiveIntegerField('опыт (XP)', default=0)
    created_at = models.DateTimeField('создан', auto_now_add=True)

    class Meta:
        verbose_name = 'профиль'
        verbose_name_plural = 'профили'

    def __str__(self):
        return self.user.username

    def level(self):
        return self.xp // 100 + 1

    def level_progress(self):
        return self.xp % 100

    def title(self):
        index = self.level() // 5
        if index >= len(TITLES):
            index = len(TITLES) - 1
        return TITLES[index]

    def next_title(self):
        index = self.level() // 5 + 1
        if index >= len(TITLES):
            return None
        return TITLES[index]

    def next_title_level(self):
        return (self.level() // 5 + 1) * 5

    def coins(self):
        earned = self.xp // 2 + (self.level() - 1) * 10
        return earned


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)