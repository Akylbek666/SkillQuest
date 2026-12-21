from .models import Achievement


ACHIEVEMENTS = [
    {'title': 'Первый шаг', 'description': 'Выполни первое задание', 'icon': '🎯', 'type': 'tasks', 'goal': 1},
    {'title': 'Набираю обороты', 'description': 'Выполни 5 заданий', 'icon': '🔥', 'type': 'tasks', 'goal': 5},
    {'title': 'Десятка', 'description': 'Выполни 10 заданий', 'icon': '🔟', 'type': 'tasks', 'goal': 10},
    {'title': 'Трудяга', 'description': 'Выполни 25 заданий', 'icon': '💪', 'type': 'tasks', 'goal': 25},
    {'title': 'Неутомимый', 'description': 'Выполни 50 заданий', 'icon': '🚀', 'type': 'tasks', 'goal': 50},
    {'title': 'Сотня', 'description': 'Набери 100 XP', 'icon': '💯', 'type': 'xp', 'goal': 100},
    {'title': 'Пять шагов вперёд', 'description': 'Дойди до 5 уровня', 'icon': '🏆', 'type': 'xp', 'goal': 400},
    {'title': 'Десятый рубеж', 'description': 'Дойди до 10 уровня', 'icon': '🌟', 'type': 'xp', 'goal': 900},
    {'title': 'Мастер своего дела', 'description': 'Дойди до 25 уровня', 'icon': '💎', 'type': 'xp', 'goal': 2400},
    {'title': 'Легенда', 'description': 'Дойди до 50 уровня', 'icon': '👑', 'type': 'xp', 'goal': 4900},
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