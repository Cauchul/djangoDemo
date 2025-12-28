from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def index(request):
    return render(request, 'blog/index.html', {
        'title': '我的博客',
        'username': 'Kylan'
    })