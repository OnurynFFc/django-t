from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template import loader
from .models import Membro

def membros(request):
    mymebers = Membro.objects.all().values()
    context ={
        'mymembers': mymebers,
    }
    return render(request,'all_members.html',context)

def home(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())

def detalhes_membro(request, id):
    membro = get_object_or_404(Membro, pk=id)

    return render(request, "detalhes_membro.html", {"membro": membro})

def testing(request):
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry'],
    }
    return render(request, 'template.html', context)