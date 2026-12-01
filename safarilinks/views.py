# safarilinks/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm 

from .models import Bus, Route, Passenger, Seat, Booking, Payment
from .forms import (
    BusForm,
    RouteForm,
    PassengerForm,
    SeatForm,
    BookingForm,
    PaymentForm,
)


def home_view(request):
    """Entry point of the system."""
    return render(request, "home.html")


def buses_view(request):
    """Lists all available buses."""
    buses = Bus.objects.all()
    return render(request, "buses.html", {"buses": buses})


def buses_details_view(request, pk):
    """Detailed view of a single bus, found by its primary key."""
    selected_bus = get_object_or_404(Bus, pk=pk)
    return render(
        request,
        "buses_details.html",
        {"bus": selected_bus},
    )


@login_required(login_url="safarilinks:login")
def bus_booking_view(request, pk):
    """Allows a logged-in user to select a specific bus and book it."""
    bus = get_object_or_404(Bus, pk=pk)
    
    passenger, created = Passenger.objects.get_or_create(
        user=request.user,
        defaults={'name': request.user.username, 'phone': ''}
    )
    
    if request.method == "POST":
        # Automatically assign an available seat to satisfy the NOT NULL constraint
        assigned_seat = Seat.objects.filter(bus=bus, is_available=True).first()
        
        Booking.objects.create(
            passenger=passenger,
            bus=bus,
            seat=assigned_seat
        )
        
        if assigned_seat:
            assigned_seat.is_available = False
            assigned_seat.save()

        messages.success(request, f"Successfully booked a trip on {bus.bus_name}!")
        return redirect("safarilinks:my_bookings")
        
    return render(request, "bus_booking_confirm.html", {"bus": bus})


# ==============================================================================
# --- USER AUTHENTICATION VIEWS ---
# ==============================================================================

def register_user_view(request):
    if request.user.is_authenticated:
        return redirect("safarilinks:account")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f"Account created for {user.username}! You can now log in.")
            return redirect("safarilinks:login")
        else:
            messages.error(request, "There was an error with your registration.")
            for error_list in form.errors.values():
                for error_msg in error_list:
                    messages.error(request, error_msg)
    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("safarilinks:account")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect("safarilinks:account")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("safarilinks:home")


@login_required(login_url="safarilinks:login")
def account_view(request):
    return render(request, "account.html")


@login_required(login_url="safarilinks:login")
def my_bookings_view(request):
    """View to list only the logged-in user's bookings."""
    # Matches the passenger profile linked to the current user
    passenger = Passenger.objects.filter(user=request.user).first()
    if passenger:
        bookings = Booking.objects.filter(passenger=passenger)
    else:
        bookings = []
        
    return render(request, "my_bookings.html", {"bookings": bookings})

# ==============================================================================
# --- ADMIN/MODEL REGISTRY VIEWS ---
# ==============================================================================

def bus_registry_view(request):
    return save_form(request, BusForm, "registry.html", "safarilinks:registry")

def route_registry_view(request):
    return save_form(request, RouteForm, "registry.html", "safarilinks:registry6")

def passengers_registry_views(request):
    return save_form(request, PassengerForm, "registry.html", "safarilinks:registry3")

def Booking_registry_view(request):
    return save_form(request, BookingForm, "registry.html", "safarilinks:registry2")

def seat_registry_view(request):
    return save_form(request, SeatForm, "registry.html", "safarilinks:registry5")

def payment_registry_view(request):
    return save_form(request, PaymentForm, "registry.html", "safarilinks:registry4")


def save_form(request, form_class, template_name, redirect_name):
    if request.method == "POST":
        form = form_class(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your information was saved successfully.")
            return redirect(redirect_name)
    else:
        form = form_class()

    return render(request, template_name, {"form": form})