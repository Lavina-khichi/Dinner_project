from django.db import models
class contact(models.Model):
    
 name = models.CharField(max_length=40)
 email=models.CharField(max_length=40)
 address=models.CharField(max_length=100)
 number=models.BigIntegerField()
    
# Create your models here.
