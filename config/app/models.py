from turtle import mode

from django.db import models


class ServiceCategory(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)


    def __str__(self):
        return self.title
    

class Mechanic(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    experince_year = models.DateField()
    phone_number = models.CharField(max_length=20)
    photo = models.ImageField(blank=True, null=True)
    is_active= models.BooleanField(default=False)
    views = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.firstname} {self.lastname} "
    

    def fullname(self):
        return f"{self.firstname} {self.lastname}"
    


class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)   
    price = models.DecimalField(max_digits=10,decimal_places=2)
    duration = models.CharField(default='2 soat')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(ServiceCategory,on_delete=models.CASCADE)
    mechanic  = models.ForeignKey(Mechanic,on_delete=models.CASCADE)

    def __str__(self):
        return self.title




