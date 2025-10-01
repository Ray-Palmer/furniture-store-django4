from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    context = {
        "title": "Home",
        "content": "The main page of our wonderful store!",
        "list": ["first", "secont"],
        "dict": {"first": 1},
        "is_authenticated": False,
    }
    return render(request, "main/index.html", context)


def about(request):
    return HttpResponse("About Page")
