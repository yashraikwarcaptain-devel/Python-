from django.shortcuts import render, HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages
# Create your views here.
def index(request):
    context={"variable":"this is sent "}
    return render(request,'index.html',context)
    # return HttpResponse("this one is call indexpage")
def about(request):
    return render(request,'about.html')
    # return HttpResponse("this is about")
def services(request):
    return render(request,'services.html')
    # return HttpResponse("this is services page bro")
def contact(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        city = request.POST.get('city')
        state = request.POST.get('state')
        zip_code = request.POST.get('zip_code')

        contact = Contact(
            first_name=first_name,
            last_name=last_name,
            username=username,
            city=city,
            state=state,
            zip_code=zip_code,
            date=datetime.today()
        )
        contact.save()
        messages.success(request,'your data has been submitted')
    return render(request, 'contacts.html')
    return render(request,'contacts.html')
    # return HttpResponse("this is contacts page bro")
    First_name =models.CharField(max_length=120)
        