from django.urls import path
from . import views

urlpatterns = [

    
    # Authentication
    path('', views.landing_page, name='landing'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Consumer routes
    path('consumer/dashboard/', views.consumer_dashboard, name='consumer_dashboard'),
    path('consumer/search/', views.search_food, name='search_food'),
    path('consumer/mess/<int:mess_id>/', views.mess_detail, name='mess_detail'),
    
    # Mess Owner routes
    path('mess/dashboard/', views.mess_dashboard, name='mess_dashboard'),
    path('mess/update-menu/<int:mess_id>/', views.update_today_menu, name='update_today_menu'),
]
