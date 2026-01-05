from django.shortcuts import render

# Create your views here.
def page1(request):
    return render(request,'myfile.html')
def page2(request):
    return render(request,'beach.html')
def page3(request):
    return render(request,'city.html')
def page4(request):
    return render(request,'mountains.html')
