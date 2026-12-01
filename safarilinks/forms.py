# safarilinks/forms.py
from django import forms
from .models import Bus, Route, Seat, Passenger, Booking, Payment

class BusForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = ["bus_number", "bus_name", "total_seats", "images", "route"]

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ["departure", "destination", "departure_time", "arrival_time", "fare"]

class SeatForm(forms.ModelForm):
    class Meta:
        model = Seat
        fields = ["bus", "seat_number", "is_available"]

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        # Ensure these match your exact Payment model fields
        fields = ["booking", "amount", "status"]

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["passenger", "bus", "seat"]

class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = ["name", "phone"]