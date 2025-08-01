from django.shortcuts import render

# Create your views here.
def home(request):
    context={
        'page_title':'home page' ,
    }
    return render(request, 'home.html',
                  context)
def courses(request):
    context={
        'page_title':'courses' ,
    }
    return render(request, 'courses.html', context)
def about(request):
    context={
        'page_title':'about us' ,
    }
    return render(request, 'about.html', context)
def login(request):
    context={
        'page_title':'login' ,
    }
    return render(request, 'login.html', context)


