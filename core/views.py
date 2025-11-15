from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from datetime import datetime, date

from .models import CustomUser, Mess, MenuItem, TodayMenu, Review, UserPreference


def register(request):
    """User registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role', 'consumer')
        phone = request.POST.get('phone_number', '')
        
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')
        
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            phone_number=phone
        )
        
        # Create preferences for consumers
        if role == 'consumer':
            UserPreference.objects.create(user=user)
        
        messages.success(request, 'Account created! Please login.')
        return redirect('login')
    
    return render(request, 'register.html')


def login_view(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.role == 'mess_owner':
                return redirect('mess_dashboard')
            return redirect('consumer_dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    
    return render(request, 'login.html')


@login_required
def logout_view(request):
    """User logout"""
    logout(request)
    return redirect('login')

def landing_page(request):
    """Landing page for MessMap"""
    if request.user.is_authenticated:
        if request.user.role == 'mess_owner':
            return redirect('mess_dashboard')
        return redirect('consumer_dashboard')
    return render(request, 'landing.html')


@login_required
def consumer_dashboard(request):
    """Consumer dashboard with nearby messes"""
    # Get user location (hardcoded for now, use HTML5 geolocation later)
    user_lat = request.GET.get('lat', 19.0760)  # Mumbai coordinates
    user_lon = request.GET.get('lon', 72.8777)
    
    # Get all active messes
    messes = Mess.objects.filter(is_active=True)
    
    # Calculate distances
    mess_list = []
    for mess in messes:
        distance = mess.calculate_distance(user_lat, user_lon)
        mess_list.append({'mess': mess, 'distance': distance})
    
    # Sort by distance
    mess_list.sort(key=lambda x: x['distance'])
    
    # Get today's serving menus
    today = date.today()
    current_time = datetime.now().time()
    
    # Determine current meal type
    if current_time < datetime.strptime('11:00', '%H:%M').time():
        current_meal = 'breakfast'
    elif current_time < datetime.strptime('16:00', '%H:%M').time():
        current_meal = 'lunch'
    elif current_time < datetime.strptime('19:00', '%H:%M').time():
        current_meal = 'snacks'
    else:
        current_meal = 'dinner'
    
    serving_now = TodayMenu.objects.filter(
        date=today,
        meal_type=current_meal,
        is_currently_serving=True
    ).select_related('mess').prefetch_related('items')
    
    context = {
        'mess_list': mess_list[:10],  # Nearest 10 messes
        'serving_now': serving_now,
        'current_meal': current_meal,
        'user_lat': user_lat,
        'user_lon': user_lon
    }
    
    return render(request, 'consumer/consumer_dashboard.html', context)


@login_required
def search_food(request):
    """Search for specific food items"""
    query = request.GET.get('q', '')
    diet_filter = request.GET.get('diet', '')
    
    if query:
        items = MenuItem.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query),
            is_available_today=True
        )
        
        if diet_filter:
            items = items.filter(diet_type=diet_filter)
        
        # Group by mess
        messes_with_items = {}
        for item in items:
            if item.mess not in messes_with_items:
                messes_with_items[item.mess] = []
            messes_with_items[item.mess].append(item)
        
        context = {
            'query': query,
            'messes_with_items': messes_with_items,
        }
        return render(request, 'consumer/consumer_search_results.html', context)
    
    return render(request, 'consumer/consumer_search.html')


@login_required
def mess_detail(request, mess_id):
    """Detailed view of a mess"""
    mess = get_object_or_404(Mess, id=mess_id)
    
    # Get user location
    user_lat = request.GET.get('lat', 19.0760)
    user_lon = request.GET.get('lon', 72.8777)
    distance = mess.calculate_distance(user_lat, user_lon)
    
    # Get today's menus
    today = date.today()
    today_menus = TodayMenu.objects.filter(
        mess=mess,
        date=today
    ).prefetch_related('items')
    
    # Get reviews
    reviews = Review.objects.filter(mess=mess).order_by('-created_at')[:5]
    
    context = {
        'mess': mess,
        'distance': distance,
        'today_menus': today_menus,
        'reviews': reviews
    }
    
    return render(request, 'consumer/consumer_mess_detail.html', context)


@login_required
def mess_dashboard(request):
    """Mess owner dashboard"""
    if request.user.role != 'mess_owner':
        return redirect('consumer_dashboard')
    
    # Get mess owned by user
    try:
        mess = Mess.objects.get(owner=request.user)
    except Mess.DoesNotExist:
        # Show message and render empty dashboard
        messages.warning(request, 'Please create your mess from the admin panel first.')
        context = {
            'mess': None,
            'today_menus': [],
            'menu_items': []
        }
        return render(request, 'mess_owner/mess_owner_dashboard.html', context)
    
    # Get today's menus
    today = date.today()
    today_menus = TodayMenu.objects.filter(
        mess=mess,
        date=today
    ).prefetch_related('items')
    
    # Get menu items
    menu_items = MenuItem.objects.filter(mess=mess)
    
    context = {
        'mess': mess,
        'today_menus': today_menus,
        'menu_items': menu_items
    }
    
    return render(request, 'mess_owner/mess_owner_dashboard.html', context)



@login_required
def update_today_menu(request, mess_id):
    """Update today's menu"""
    mess = get_object_or_404(Mess, id=mess_id, owner=request.user)
    
    if request.method == 'POST':
        meal_type = request.POST.get('meal_type')
        item_ids = request.POST.getlist('items')
        serving_start = request.POST.get('serving_start')
        serving_end = request.POST.get('serving_end')
        is_serving = request.POST.get('is_serving') == 'on'
        
        today = date.today()
        
        # Get or create today's menu
        menu, created = TodayMenu.objects.get_or_create(
            mess=mess,
            date=today,
            meal_type=meal_type,
            defaults={
                'serving_start_time': serving_start,
                'serving_end_time': serving_end,
                'is_currently_serving': is_serving
            }
        )
        
        if not created:
            menu.serving_start_time = serving_start
            menu.serving_end_time = serving_end
            menu.is_currently_serving = is_serving
            menu.save()
        
        # Update items
        menu.items.clear()
        for item_id in item_ids:
            menu.items.add(item_id)
        
        messages.success(request, 'Menu updated successfully!')
        return redirect('mess_dashboard')
    
    menu_items = MenuItem.objects.filter(mess=mess)
    
    context = {
        'mess': mess,
        'menu_items': menu_items,
        'meal_types': MenuItem.MEAL_TYPE_CHOICES
    }
    
    return render(request, 'mess_owner/mess_owner_update_menu.html', context)
