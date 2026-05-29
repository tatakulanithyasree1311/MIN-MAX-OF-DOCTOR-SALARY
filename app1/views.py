from django.shortcuts import render,redirect
from django.http import HttpResponse
from.models import Doctor
from.models import employee
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate

def app1view(request):
    if request.method == 'GET':
        return render(request, 'app1/insert.html')

    if request.method == 'POST':
        v1 = request.POST['t1']
        v2 = request.POST['t2']
        res = int(v1) + int(v2)   # convert to int
        
        return render(request, 'app1/subtract.html')

    if request.method == 'POST':
        v1 = request.POST['t1']
        v2 = request.POST['t2']
        res = int(v1) - int(v2) 
        

        #return render(request, 'app1/subtract.html', {'msg': res})
    
def insertview(request):
    if request.method=='GET':
        return render(request,'app1/home.html')
    if request.method=='POST':
        #id=int(request.POST['id'])
        dname=request.POST['dname']
        sal=int(request.POST['sal'])
        dobj=Doctor(dname=dname,sal=sal)
        dobj.save()
        return render(request,'app1/home.html',{'msg':'inserted sucessfully...' })
def insertview1(request):
    if request.method=='GET':
        return render(request,'app1/emp.html')
    if request.method=='POST':
        #id=int(request.POST['id'])
        ename=request.POST['ename']
        sal=int(request.POST['sal'])
        eobj=employee(ename=ename,sal=sal)
        eobj.save()
        return render(request,'app1/emp.html',{'msg':'inserted sucessfully...' })
    
def selectview(request):
    if request.method=='GET':
        doct=Doctor.objects.all()
        return render(request,'app1/record.html',{'doctor':doct})
    if request.method=='POST':
        min=int(request.POST['min'])
        max=int(request.POST['max'])
        doct=Doctor.objects.filter(sal__range=(min,max))
        return render(request,'app1/record.html',{'doctor':doct})
def updatedoctor(request,dname):
    if request.method=='GET':
        dobje=Doctor.objects.get(dname=dname)
        return render(request,'app1/update.html',{'doctor':dobje})
    if  request.method=='POST':
        dname=request.POST['dname']
        sal=int(request.POST['sal'])
        dj=Doctor.objects.filter(dname=dname).update(dname=dname,sal=sal)
        return redirect('selectdoctor')
def deletedoctor(request,dname):
    if request.method=='GET':
        doct=Doctor.objects.get(dname=dname)
        return render(request,'app1/delete.html',{'doctors':doct})
    if request.method=='POST':
        doct=Doctor.objects.get(dname=dname).delete()
        return redirect('selectdoctor')
    #employee data record
def selectview1(request):
    if request.method=='GET':
        emp=employee.objects.all()
        return render(request,'app1/record-emp.html',{'employee':emp})   
def updateemployee(request,ename):
    if request.method=='GET':
        eobje=employee.objects.get(ename=ename)
        return render(request,'app1/update-emp.html',{'employee':eobje})
    if  request.method=='POST':
        ename=request.POST['ename']
        sal=int(request.POST['sal'])
        ej=employee.objects.filter(ename=ename).update(ename=ename,sal=sal)
        return redirect('selectemployee')
def deleteemployee(request,ename):
    if request.method=='GET':
        emp=employee.objects.get(ename=ename)
        return render(request,'app1/delete-emp.html',{'employee':emp})
    if request.method=='POST':
        emp=employee.objects.get(ename=ename).delete()
        return redirect('selectemployee') 
def signupview(request):
    if request.method=='GET':
        emptyform=UserCreationForm()
        return render(request,'app1/signup.html',{'form':emptyform})
    if request.method=='POST':
        dataform=UserCreationForm(request.POST)
        if dataform.is_valid()==True:
            dataform.save()
            return redirect('loginurl')
        else:
            return render(request,'app1/signup.html',{'form':dataform})
def loginview(request):
    if request.method=='GET':
        return render(request,'app1/login.html')
    if request.method=='POST':
        uname=request.POST['uname']
        pwd=request.POST['pwd']
        valid_user=authenticate(request,username=uname,password=pwd)
        if valid_user==None:
            return redirect('loginurl')
        else:
            return redirect('selectdoctor')
def mainview(request):
    if request.method=='GET':
        return render(request,'app1/main.html')        