from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Achievement
from .utils import ACHIEVEMENTS

# Create your views here.

@login_required
def achievement_list(request):
    earned = Achievement.objects.filter(user=request.user)
    earned_titles = [a.title for a in earned]
    return render(request, 'achievements/achievement_list.html', {
        'achievements': ACHIEVEMENTS,
        'earned_titles': earned_titles,
    })