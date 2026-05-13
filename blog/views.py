from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Post
# Create your views here.
def welcome(request):
    return render(request, 'welcome.html')

@login_required
def home(request):
    posts=Post.objects.all()
    return render(request,'blog/home.html',{'posts':posts})
