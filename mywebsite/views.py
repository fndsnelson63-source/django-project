from django.shortcuts import render

def home(request):
    data = {
        'title': 'home new',
    }
    return render(request, 'index.html', data)


def aboutus(request):
    return render(request, 'about.html')


def contactus(request):
    return render(request, 'contact.html')


def services(request):
    return render(request, 'service.html')