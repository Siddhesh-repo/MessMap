from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from math import radians, sin, cos, sqrt, atan2

class CustomUser(AbstractUser):
    """Two-role user model"""
    ROLE_CHOICES = [
        ('consumer', 'Consumer'),
        ('mess_owner', 'Mess Owner'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='consumer')
    phone_number = models.CharField(max_length=15, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

class Mess(models.Model):
    """Mess/Canteen with location"""
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="owned_messes")
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    # Location coordinates
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    
    # Timing
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    
    # Status
    contact_number = models.CharField(max_length=15)
    is_open_now = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    
    # Image
    image = models.ImageField(upload_to="mess_images/", blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    def calculate_distance(self, user_lat, user_lon):
        """Calculate distance from user location in km"""
        R = 6371  # Earth's radius in km
        
        lat1, lon1 = radians(float(user_lat)), radians(float(user_lon))
        lat2, lon2 = radians(float(self.latitude)), radians(float(self.longitude))
        
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        
        return round(R * c, 2)
    
    class Meta:
        verbose_name_plural = "Messes"

class MenuItem(models.Model):
    """Food items"""
    DIET_CHOICES = [
        ('veg', 'Vegetarian'),
        ('non_veg', 'Non-Vegetarian'),
        ('vegan', 'Vegan'),
        ('jain', 'Jain'),
    ]
    
    MEAL_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('snacks', 'Snacks'),
        ('dinner', 'Dinner'),
    ]
    
    mess = models.ForeignKey(Mess, on_delete=models.CASCADE, related_name="menu_items")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    diet_type = models.CharField(max_length=10, choices=DIET_CHOICES)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPE_CHOICES)
    image = models.ImageField(upload_to="menu_items/", blank=True, null=True)
    
    is_available_today = models.BooleanField(default=True)
    available_until = models.TimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.mess.name}"

class TodayMenu(models.Model):
    """Real-time daily menu"""
    mess = models.ForeignKey(Mess, on_delete=models.CASCADE, related_name="today_menus")
    date = models.DateField(default=timezone.now)
    meal_type = models.CharField(max_length=20, choices=MenuItem.MEAL_TYPE_CHOICES)
    items = models.ManyToManyField(MenuItem, related_name="served_today")
    
    is_currently_serving = models.BooleanField(default=False)
    serving_start_time = models.TimeField()
    serving_end_time = models.TimeField()
    special_note = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.mess.name} - {self.get_meal_type_display()} - {self.date}"
    
    class Meta:
        unique_together = ['mess', 'date', 'meal_type']

class Review(models.Model):
    """Mess reviews"""
    mess = models.ForeignKey(Mess, related_name="reviews", on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['mess', 'user']

class UserPreference(models.Model):
    """Consumer preferences"""
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    preferred_diet_types = models.JSONField(default=list)
    favorite_messes = models.ManyToManyField(Mess, blank=True)
    max_distance_km = models.DecimalField(max_digits=4, decimal_places=2, default=2.0)
