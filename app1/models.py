from django.db import models

class Doctor(models.Model):    #id = models.IntegerField()
    dname = models.CharField(max_length=40)
    sal = models.IntegerField()
    
class employee(models.Model):
    ename = models.CharField(max_length=40)  
    sal = models.IntegerField()
