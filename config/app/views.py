from unicodedata import category

from django.shortcuts import render,redirect
from django.http import HttpRequest, HttpResponse

from .models import ServiceCategory,Service,Mechanic
from .forms import CategoryServiceForm, ServiceForm,MechanicForm

def home(request):

    services_categories = ServiceCategory.objects.all()
    services = Service.objects.all()
    mechanics = Mechanic.objects.all()

    context = {
        'title': 'Service',
        'services_categories': services_categories,
        'services': services,
        'mechanics': mechanics
    }

    return render(request,'app/index.html',context)

def service_by_category(request,mechanic_id):
    services_categories = ServiceCategory.objects.all()
    mechanics = Mechanic.objects.all()
   
    

    services_category = ServiceCategory.objects.get(id=mechanic_id)

    context = {
        'title': services_category.title,
        'services_categories': services_categories,
        'mechanics':mechanics
    }


    return render(request,'app/index.html',context)


def service_detail(request, pk):
    service = Service.objects.get(pk=pk)

    context = {
        'title': f"{service.title}",
        'service': service
    }

    return render(request,'app/detail_service.html',context)



def mechanic_detail(request, id):
    mechanic = Mechanic.objects.get(id=id)

    context = {
        'title': f"{mechanic.firstname} {mechanic.lastname}",
        'mechanic': mechanic
    }


    return render(request, 'app/detail.html',context)

def create_category_service(request: HttpRequest):

    if request.method == 'POST':
        form = CategoryServiceForm(data=request.POST)
        if form.is_valid():
            category_service = form.save()
            return redirect('create_mechanic')


    context = {
        'form': CategoryServiceForm()
    }

    return render(request,'app/create_service_category.html',context)


def create_service(request: HttpRequest):

    if request.method == 'POST':
        form = ServiceForm(data=request.POST)
        if form.is_valid():
            service = form.save()
            return redirect('home')

    context = {
        'form': ServiceForm()
    }

    return render(request,'app/create_service.html',context) 


def create_mechanic(request: HttpRequest):

    if request.method == 'POST':
        form = MechanicForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            mechanic = form.save()
            return redirect('create_service')


    context = {
        'form': MechanicForm()
    }

    return render(request,"app/create_mechanic.html",context)






