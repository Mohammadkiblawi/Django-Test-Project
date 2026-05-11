from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Post
# Create your views here.
def index(request):
    return HttpResponse("Hello, world. You're at the blog index.")

@login_required
def home(request):
    posts=Post.objects.all()
    return render(request,'blog/home.html',{'posts':posts})
