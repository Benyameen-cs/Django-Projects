from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def teacher_list(req):
    return HttpResponse('Teacher list are here ')   


def teacher_detail(req , name ):
    return HttpResponse(f'Teacher {name} details are here ')

