from django.shortcuts import render
def index(request):
    return HttpResponse("Страница приложения women.")
from women.views import index
def categories(request):
    return HttpResponse("<h1>Статьи по категориям</h1>")
from women import views
from django.urls import path




