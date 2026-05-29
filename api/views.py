from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from app1.models import Doctor
from.serializer import DocSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
import json
@api_view(['GET'])
def getdoctorapi(request):
    if request.method=='GET':
        doct=Doctor.objects.all()
        doct_objs=DocSerializer(doct,many=True)
        return Response(doct_objs.data)
        #doct_data=[{'dname':obj.dname,'sal':obj.sal} for obj in doct]
        #print(doct_data)
        #json_data=json.dumps(doct_data)
        #print(json_data)
        #return JsonResponse(json_data,safe=False)
        #return HttpResponse("api calling....")"""
   
