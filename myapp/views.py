from http.client import responses

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages


# Create your views here.


def home(request):
    logged = request.session.get('isLogin', False)
    name = request.session.get('username','Guest')
    items = request.session.get('items',['Banana','Apple','Mango'])

    context = {
    'username': name,
    'isLogin': logged,
    'items': items
    }
    return render(request,"home.html", context)

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'Sophia' and password == '123':
            request.session['username'] = username
            request.session['isLogin'] = True
            return redirect('home')
        else:
            messages.error(request,'Incorrect Username or Password')

    return render(request,"login.html")

def editProfile_view(request):
    username = request.session.get('username')
    items = request.session.get('items', ['Apple', 'Banana', 'Avocado'])

    if request.method == 'POST':
        username = request.POST.get('username')
        items = [
            request.POST.get("item1"),
            request.POST.get("item2"),
            request.POST.get("item3")
        ]

        request.session['username'] = username
        request.session['items'] = items
        return redirect("home")

    context = {
        'username':username,
        'items': items
    }
    return render(request,"editProfile.html",context)


def logout_view(request):
    request.session.flush()
    return redirect("home")