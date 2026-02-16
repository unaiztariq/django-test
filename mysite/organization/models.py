from django.db import models

# Create your models here.

class patient(models.Model):
    user_id = models.IntegerField()
    name = models.CharField(max_length=200)
    clinic = models.CharField(max_length=200)
    claims = models.CharField(max_length=200)
    insurance = models.BigIntegerField()
    def __str__(self):
        return f"{self.name}--{self.user_id}---{self.insurance}"
    
class apply(models.Model):
    name= models.CharField(max_length=200)
    gender= models.CharField(max_length=200)
    disease= models.CharField(max_length=200)
    service= models.CharField(max_length=200)
    accept= models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name}--{self.disease}"
    
    

