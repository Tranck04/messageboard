from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home_page_view(request):
    return HttpResponse("Welcome to my personal website!")

def about_page_view(request):
    context = {
        "name": "Tracy",
        "hobbies": ["coding", "traveling", "cooking"],
    }
    return render(request, "pages/about.html", context)