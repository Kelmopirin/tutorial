from django.db import models

# Create your models here.

class Member(models.Model):
  firstname = models.CharField(max_length=255)
  lastname = models.CharField(max_length=255)
  phonenumber = models.IntegerField()
  joined = models.DateField(auto_now_add=True)
