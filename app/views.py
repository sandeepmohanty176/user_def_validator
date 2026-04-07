from django.shortcuts import render
from app.forms import *
from django.http import HttpResponse

# Create your views here.
def contact(request):
    CFO=ContactFrom()
    d={'CFO':CFO}
    if request.method=='POST':
        CFDO=ContactFrom(request.POST)
        if CFDO.is_valid():
            return HttpResponse(str(CFDO.cleaned_data))
        else:
            return HttpResponse('invalid data')
    return render(request,'contact.html',d)