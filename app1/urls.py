from django.urls import path
from.import views

urlpatterns =[
    path('',views.app1view),
    path('insert/',views.insertview),
    path('record/',views.selectview,name='selectdoctor'),
    path('update/<str:dname>/',views.updatedoctor,name='doctorurl'),
    path('delete/<str:dname>/',views.deletedoctor,name='deletedoctorurl'),
    path('insert1/',views.insertview1),
    path('record1/',views.selectview1,name='selectemployee'),  #employee record
    path('update1/<str:ename>/',views.updateemployee,name='employeeurl'),
    path('delete1/<str:ename>/',views.deleteemployee,name='deleteemployeeurl'),
    path('main/',views.mainview,name='mainurl'),
    path('signup/',views.signupview,name='signupurl'),
    path('login/',views.loginview,name='loginurl'),
]   