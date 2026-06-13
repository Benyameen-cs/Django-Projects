from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.



def student_list(req):
    return HttpResponse('Students list are here ')




def student_detail(req , id):
    return HttpResponse(f'Students id : {id} details are here ...')