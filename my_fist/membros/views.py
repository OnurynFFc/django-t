from django.shortcuts import render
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

def detalhes_membros(request, id):
    membro = get_object_or_404(Membro, pk=id)

    return render(request, "detalhes_membro.html", {"membro": membro})