from django.shortcuts import render
from django.http import HttpRequest
from django.http import HttpResponse


def home(request):
    return HttpResponse("hello world")

