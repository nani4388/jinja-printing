from django.shortcuts import render
def jinjaprint(request):
    d={'name':'nani'}
    return render(request,'jinjaprint.html',d)
