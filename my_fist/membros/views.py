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