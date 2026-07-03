from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("""<h1>Hey I am a Django Server.</h1>
                        <p>Hey this is coming from Django server</p>
                        <hr>
                        <h3>Hope you like it</h3>""")

def success_page(request):
    print("*" * 10)
    return HttpResponse("<h1>Hey this is a Success page.</h1>")

def htmlpg(request):
    people = [
        {'name' : 'Suhel','age' : 19 },
        {'name' : 'Suhani','age' : 20 },
        {'name' : 'Shrea','age' : 18 },

    ]

    return render(request, "home/index.html" , context= {'people' : people})