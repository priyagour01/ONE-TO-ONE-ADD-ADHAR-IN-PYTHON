from django.shortcuts import render
from.models import Student
from.models import *
from.models import Department
from.models import Student1
# Create your views here.
def fa(req):
    stu_data = Student.objects.get(id=1)
    print(stu_data.name)
    print(stu_data.email)
    print(stu_data.contact)
    print(stu_data.adhar_no)
    print(stu_data.adhar_no.adhar_no)
    print(stu_data.adhar_no.created_by)
    print(stu_data.adhar_no.created_date)

def ra(req):
    a_data = Adhar.objects.get(id=1)
    print(a_data.adhar_no)    
    print(a_data.created_by)    
    print(a_data.created_date)    
    print(a_data.stu_info)    
    print(a_data.stu_info.name)    
    print(a_data.stu_info.email)    
    print(a_data.stu_info.contact)    

    # print('it\'s python class')

    # # print('this  'is' python class')
    # print('it\'s \'python\' class')


# ONE TO MANY
def dep(req):
    # d_data =Department.objects.get(id=1)
    # print(d_data.d_name)    
    # print(d_data.dep_info)    
    # print(d_data.dep_info.name)    
    # print(d_data.dep_info.email)    
    # print(d_data.dep_info.contact)    
    
    dep =Department.objects.get(d_name='ECE')
    all_stu =dep.dep_info.all()
    print(all_stu)
    for i in all_stu:
        print(i)

def stu_1(req):
    s_data =Student1.objects.get(id=1)
    print(s_data.name)    
    print(s_data.email)    
    print(s_data.contact)    
    # print(s_data.dep_info)     
    print(s_data.d_name.d_name)
    x = s_data.d_name
    print(x.d_name)    