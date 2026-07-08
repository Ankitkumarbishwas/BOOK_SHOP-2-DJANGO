from django.shortcuts import render,redirect
from .models import Genre,Book
from django.db.models import Q
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
# Create your views here.
def homepage(req):
    data ={
        "genre" : Genre.objects.all(),
        "books" : Book.objects.all()
    }
    return render(req, "home.html",data)


def search(req):
    if req.GET.get("search"):
        search = req.GET.get("search")
        query = Q(title__icontains=search) | Q(author__icontains=search) | Q(isbn=search)

        data = {
            "genre" : Genre.objects.all(),
            "books" : Book.objects.filter(query),
            "search" : req.GET.get("search")
        }
    return render(req, "filter.html", data)

def filterbyGenre(req, genre_id):
    if genre_id:
         data = {
            "genre" : Genre.objects.all(),
            "books" : Book.objects.filter(genre__id=genre_id),
            "genreobj" : Genre.objects.get(id=genre_id)
        }
    return render(req, "filter.html", data)

def bookDetails(req, book_id):
    if book_id:
        data ={
            "genre" : Genre.objects.all(),
            "book" : Book.objects.get(id=book_id),
            "related_books" : Book.objects.exclude(id=book_id)
        }
        return render(req, "book_details.html", data)


def login(req):
    form = AuthenticationForm(req.POST or None)
    if req.method == "POST":
        username = req.POST.get("username")
        password = req.POST.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            auth_login(req, user)
            return redirect('home')
        else:
            print("Invalid credentials")
    data ={
        "loginForm" : form
    }
    return render(req,"login.html",data)


def register(req):
    form = UserCreationForm(req.POST or None)
    if req.method == "POST":
        if form.is_valid():
            data = form.save(commit=False)
            data.fname = req.POST.get("fname")
            data.lname = req.POST.get("lname")
            data.email = req.POST.get("email")
            data.save()
            return redirect('login')
    data ={
        "registerForm" : form
    }
    return render(req,"register.html",data)

def logout(req):
    auth_logout(req)
    return redirect('home')