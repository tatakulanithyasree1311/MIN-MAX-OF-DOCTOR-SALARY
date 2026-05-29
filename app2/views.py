from django.shortcuts import render
from django.shortcuts import render
from django.http import HttpResponse
def app2view(request):
    response_obj=HttpResponse("I LOVE MY MOM")
    return response_obj
# Create your views here.
