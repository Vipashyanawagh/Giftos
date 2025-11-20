
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Customer
from django.contrib.auth import authenticate,login

def index(request):
    name=request.session.get('name')
    if name is not None:
       return render(request,'index.html',{'name':name})
    else:
      return render(request, "login.html")


def shop(request):
   name=request.session.get('name')
   if name is not None:
      return render(request,'shop.html',{'name':name})
   else:
     return render(request, "login.html")

def why(request):
   name=request.session.get('name')
   if name is not None:
      return render(request,'why.html',{'name':name})
   else:
      return render(request,'login.html')

def testimonial(request):
   name=request.session.get('name')
   if name is not None:
      return render(request,'testimonial.html',{'name':name})
   else:
      return render(request,'login.html')
   
def contact(request):
   return render(request,'contact.html')   
   
def userdtl(request):
   user_id=request.session.get("data")   
   # Session me sirf ID store karna best hai
   user=Customer.objects.get(id=user_id)
   #DB se data fetch 
  
   return render(request,'userdtl.html',{"user":user})



  
def login(request):
    request.session.flush()

    if request.method == 'POST':
        unm1 = request.POST.get('unm')
        pw1 = request.POST.get('pw')

        try:
            data = Customer.objects.get(unm=unm1, pw=pw1)
            request.session['name'] = unm1
            request.session['data'] = data.id
            return redirect('/')
        except Customer.DoesNotExist:
            return render(request, 'login.html')

    return render(request, 'login.html')

      

   
def regis(request):
    if request.method == 'POST':
        cname = request.POST.get('cnm')   # form field → model field
        cadd = request.POST.get('cadd')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        unm = request.POST.get('unm')
        pw = request.POST.get('pw')

        Cust = Customer(
            cname=cname,
            cadd=cadd,
            email=email,
            phone=phone,
            unm=unm,
            pw=pw
        )
        Cust.save()

        return render(request, 'login.html')

    return render(request, 'registration.html')

  






