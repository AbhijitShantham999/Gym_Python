from django.shortcuts import render

def home(request):
    return render(request,'gymapp/home.html')

def members(request):
    return render(request,'gymapp/members.html')

def plans(request):
    return render(request,'gymapp/plans.html')

def payments(request):
    return render(request,'gymapp/payments.html')