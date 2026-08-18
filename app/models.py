from django.db import models

# Create your models here.
class Student(models.Model):
  sid=models.IntegerField(primary_key=True)
  sname=models.CharField(max_length=30)
  sage=models.IntegerField()
  semail=models.EmailField()
  course=models.CharField(max_length=50)

class New_Admin(models.Model):
  aname=models.CharField(max_length=30)
  upass=models.CharField(max_length=128)