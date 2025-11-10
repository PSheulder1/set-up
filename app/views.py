from django.shortcuts import render

from .models import Info

# Create your views here.


def index(request):
    if request.method=="POST":
        name = request.POST.get('name')
        service = request.POST.get('service')

        save = Info.objects.create(name=name, service=service)

    return render(request, 'index.html')