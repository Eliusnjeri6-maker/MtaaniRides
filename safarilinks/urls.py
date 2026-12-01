# safarilinks/urls.py
from django.urls import path
from . import views

app_name = 'safarilinks'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('buses/', views.buses_view, name='buses'),
    path('buses/<int:pk>/', views.buses_details_view, name='buses_details'),
    
    # Booking Path
    path('book/<int:pk>/', views.bus_booking_view, name='bus_booking'),

    # Auth & Account Views
    path('register/', views.register_user_view, name='user_register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('account/', views.account_view, name='account'),
    path('bookings/', views.my_bookings_view, name='my_bookings'),
    
    # Registries / Forms
    path('registry/bus/', views.bus_registry_view, name='registry'),
    path('registry/booking/', views.Booking_registry_view, name='registry2'),
    path('registry/passenger/', views.passengers_registry_views, name='registry3'),
    path('registry/payment/', views.payment_registry_view, name='registry4'),
    path('registry/seat/', views.seat_registry_view, name='registry5'),
    path('registry/route/', views.route_registry_view, name='registry6'),
]