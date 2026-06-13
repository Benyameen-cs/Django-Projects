from django.shortcuts import render

from django.http import HttpResponse


# Create your views here.


def course_list(req):
    return HttpResponse('All courses are here ...')



def course_detail(req , id  , name):
    return HttpResponse(f'Course detail with id : {id} and name : {name} ...')


