from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render

def home(request):
    #template = loader.get_template('Home.html')
    #return HttpResponse(template.render())
    return render(request, 'Home.html')