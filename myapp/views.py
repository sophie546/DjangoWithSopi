from http.client import responses

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages


# Create your views here.


def home(request):
    logged = request.session.get('isLogin',False)
    username = request.session.get('username','Guest')
    items = request.session.get('items',[])

    if logged:
        context = {
            'username' : username,
            'items' : items,
            'isLogin' : logged,
        }
    else:
        context = {
            'username': None,
            'items': [],
            'isLogin': False,
        }
    return render(request,'home.html',context)


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'Sophia' and password == '123':
            request.session['isLogin'] = True
            request.session['username'] = username
            if 'items' not in request.session:
                request.session['items'] = ['Apple','Banana','Avocado']
            return redirect('home')
        else:
            request.session['isLogin'] = False
            messages.error(request, 'Username or password is incorrect')

    return render(request,'login.html')

def logout_view(request):
    request.session.flush()
    logged = request.session.get('isLogin',False)
    return redirect('home')

def edit_profile(request):
    username = request.session.get('username','')
    items = request.session.get('items',['Apple','Banana','Avocado'])

    if request.method == 'POST':
        username = request.POST.get('username')
        request.session['username'] = username

        items = [
            request.POST.get('item1'),
            request.POST.get('item2'),
            request.POST.get('item3')
        ]
        request.session['items'] = items
        return redirect('home')

    context = {
        'username' : username,
        'items': items
    }
    return render(request,'editProfile.html',context)

