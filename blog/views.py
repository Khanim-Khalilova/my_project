from django.shortcuts import render

# Create your views here.
def main_page(request):
    return render(request,"blog/project.html")

def articles(request):
    pass

def details(request):
    pass
