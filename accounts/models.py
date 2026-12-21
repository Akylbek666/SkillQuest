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

AVATAR_CHOICES = [
    ('m', 'Парень'),
    ('f', 'Девушка'),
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
    avatar = models.CharField(max_length=10, choices=AVATAR_CHOICES, default='m')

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
        spent = 0
        for user_item in self.user.useritem_set.all():
            spent += user_item.item.price
        return earned - spent


    def look(self):
        look = {'base': self.avatar, 'head': '', 'glasses': '', 'face': '', 'top': '',
                'bottom': '', 'shoes': '', 'costume': '', 'pet': ''}
        for user_item in self.user.useritem_set.filter(is_equipped=True):
            look[user_item.item.slot] = user_item.item.code
        return look



@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)



class Item(models.Model):
    SLOT_CHOICES = [
        ('head', 'Головной убор'),
        ('glasses', 'Очки'),
        ('face', 'Лицо'),
        ('top', 'Верх'),
        ('bottom', 'Низ'),
        ('shoes', 'Обувь'),
        ('costume', 'Костюм'),
        ('pet', 'Питомец'),
    ]

    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=10)
    code = models.CharField(max_length=20, default='')
    slot = models.CharField(max_length=20, choices=SLOT_CHOICES)
    price = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.icon} {self.name}'


class UserItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    is_equipped = models.BooleanField(default=False)
    bought_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} — {self.item.name}'