# karen/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SessionBooking, ContactMessage

def home_view(request):
    return render(request, 'home.html')

def about_view(request):
    return render(request, 'about.html')

def services_view(request):
    return render(request, 'services.html')

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        if not name or not email or not message:
            messages.error(request, "Please fill in all required fields.")
            return redirect("contact")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect("contact")

    return render(request, 'contact.html')

def register_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        session_date = request.POST.get("session_date")
        message = request.POST.get("message")

        if not name or not email or not phone or not session_date:
            messages.error(request, "Please fill in all required fields.")
            return redirect("register")

        SessionBooking.objects.create(
            name=name,
            email=email,
            phone=phone,
            session_date=session_date,
            message=message
        )

        messages.success(request, "Your booking has been submitted successfully!")
        return redirect("register")

    return render(request, 'register.html')




