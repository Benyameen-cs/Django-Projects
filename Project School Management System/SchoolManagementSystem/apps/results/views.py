from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def result_list(req):
    return HttpResponse('All Results are here ...')


def result_detail(req , id):
    return HttpResponse(F'Result of id : {id} are this one ... ')