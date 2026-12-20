from .models import Achievement


ACHIEVEMENTS = [
    {'title': 'Первый шаг', 'description': 'Выполни первое задание', 'icon': '🎯', 'type': 'tasks', 'goal': 1},
    {'title': 'Набираю обороты', 'description': 'Выполни 5 заданий', 'icon': '🔥', 'type': 'tasks', 'goal': 5},
    {'title': 'Сотня', 'description': 'Набери 100 XP', 'icon': '💯', 'type': 'xp', 'goal': 100},
    {'title': 'Уровень 5', 'description': 'Дойди до 5 уровня', 'icon': '🏆', 'type': 'xp', 'goal': 400},
]


def check_achievements(user, xp, tasks_done):
    new_achievements = []
    for a in ACHIEVEMENTS:
        if a['type'] == 'tasks':
            value = tasks_done
        else:
            value = xp

        if value >= a['goal']:
            achievement, created = Achievement.objects.get_or_create(
                user=user,
                title=a['title'],
                defaults={'description': a['description'], 'icon': a['icon']},
            )
            if created:
                new_achievements.append(a)
    return new_achievements