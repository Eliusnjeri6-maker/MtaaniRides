# safarilinks/admin.py (Complete file)

from django.contrib import admin
from .models import Route, Bus, Seat, Passenger, Booking, Payment

# These models use standard admin registration
admin.site.register(Route)
admin.site.register(Bus)
admin.site.register(Seat)
admin.site.register(Passenger)
admin.site.register(Booking)
admin.site.register(Payment)