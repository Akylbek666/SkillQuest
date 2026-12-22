from skills.models import Skill, Task, Goal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from skills.models import Skill, Task
from .models import Profile, Item, UserItem, AVATAR_CHOICES


# Create your views here.


def home(request):
    if request.user.is_authenticated:
        profile, created = Profile.objects.get_or_create(user=request.user)
        goals = Goal.objects.filter(skill__user=request.user, status='active')[:3]
        return render(request, 'home_user.html', {'profile': profile, 'goals': goals})

    demo_look = {
        'base': 'm', 'head': 'crown', 'glasses': 'sun', 'face': '',
        'top': 'jacket', 'bottom': 'jeans', 'shoes': 'sneakers',
        'costume': '', 'pet': 'cat',
    }
    return render(request, 'home.html', {'demo_look': demo_look})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    skills_count = Skill.objects.filter(user=request.user).count()
    tasks_done = Task.objects.filter(goal__skill__user=request.user, is_completed=True).count()
    achievements_count = request.user.achievement_set.count()

    return render(request, 'dashboard.html', {
        'profile': profile,
        'skills_count': skills_count,
        'tasks_done': tasks_done,
        'achievements_count': achievements_count,
    })



@login_required
def shop(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    owned_ids = [ui.item_id for ui in UserItem.objects.filter(user=request.user)]

    groups = []
    for slot, slot_name in Item.SLOT_CHOICES:
        items = Item.objects.filter(slot=slot).order_by('price')
        groups.append({'name': slot_name, 'items': items})

    return render(request, 'shop.html', {
        'profile': profile,
        'groups': groups,
        'owned_ids': owned_ids,
    })


@login_required
def buy_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        profile, created = Profile.objects.get_or_create(user=request.user)
        if UserItem.objects.filter(user=request.user, item=item).exists():
            messages.info(request, 'Эта вещь у тебя уже есть')
        elif profile.coins() < item.price:
            messages.error(request, 'Не хватает монет')
        else:
            UserItem.objects.create(user=request.user, item=item)
            messages.success(request, f'Куплено: {item.icon} {item.name} за {item.price} 🪙')
    return redirect('shop')



@login_required
def inventory(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    user_items = UserItem.objects.filter(user=request.user).order_by('item__slot')
    return render(request, 'inventory.html', {
        'profile': profile,
        'user_items': user_items,
        'avatars': AVATAR_CHOICES,
    })


@login_required
def equip_item(request, pk):
    user_item = get_object_or_404(UserItem, pk=pk, user=request.user)
    if request.method == 'POST':
        if user_item.is_equipped:
            user_item.is_equipped = False
            user_item.save()
            messages.info(request, f'Снято: {user_item.item.icon} {user_item.item.name}')
        else:
            UserItem.objects.filter(user=request.user, item__slot=user_item.item.slot).update(is_equipped=False)
            user_item.is_equipped = True
            user_item.save()
            messages.success(request, f'Надето: {user_item.item.icon} {user_item.item.name}')
    return redirect('inventory')


@login_required
def set_avatar(request):
    if request.method == 'POST':
        avatar = request.POST.get('avatar')
        allowed = [value for value, name in AVATAR_CHOICES]
        if avatar in allowed:
            profile, created = Profile.objects.get_or_create(user=request.user)
            profile.avatar = avatar
            profile.save()
            messages.success(request, 'Аватар изменён')
    return redirect('inventory')