from django.shortcuts import render, redirect
from django.contrib import messages
from .utils import get_or_create_user
from .models import Members


def sign_up(request):
    uid = get_or_create_user(request)
    if Members.objects.filter(uid=uid):
        messages.info(request, "You have filled this form")
        return redirect("home")

    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        department = request.POST.get("department")
        dutyChoice = request.POST.get("dutyChoice")

        member = Members.objects.create(
            uid=uid,
            name=name,
            phone_number=phone,
            department=department,
            duty=dutyChoice
            )
        
    return render(request, 'sign_up.html')