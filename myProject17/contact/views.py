from django.shortcuts import render
from django.http import HttpResponse
from .models import contact


# Create your views here.

def contact_form(request):
    return render(request, 'blog/contact.html')

def submit_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')

        if name and message:
            contact.objects.create(name=name, message=message)
            return HttpResponse(f"Thank you for your message,{name}")
        else:
            return HttpResponse("Please Provide both name and message.")
            
    return render(request, 'blog/contact.html')