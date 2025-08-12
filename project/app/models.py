from django.db import models

# Create your models here.
# PARENT TO CHILD : FORWORD ACCESS
class Adhar(models.Model):
    adhar_no =models.IntegerField()
    created_by =models.CharField(max_length=90)
    created_date = models.DateField()

    class Meta:
        db_table="Adhar"
        verbose_name_plural = "Aadhar"
        ordering =['adhar_no']      #isse ye hota h ki data ko 
    def __str__(self):
        return str(self.adhar_no)

# CHILD TO PARENT : REVERSE ACCESS
class Student(models.Model):
    name = models.CharField(max_length=50)
    email =models.EmailField()
    contact = models.IntegerField()
    adhar_no =models.OneToOneField(Adhar,on_delete=models.PROTECT,related_name="stu_info")
     
    def __str__(self):
        return str(self.name) 


class Department(models.Model):
    d_name = models.CharField(max_length=50,unique=True)

class Student1(models.Model):
    name =models.CharField(max_length=50)
    email =models.EmailField()
    contact =models.IntegerField()
    d_name = models.ForeignKey(Department,on_delete=models.PROTECT,related_name='dep_info')

    def __str__(self):
        return self.name   