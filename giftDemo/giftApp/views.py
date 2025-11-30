
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Customer
from django.contrib.auth import authenticate,login
from .models import ImageUploader 
from django.http import HttpResponseRedirect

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

  
def login(request):
    request.session.flush()

    if request.method == 'POST':
        unm1 = request.POST.get('unm')
        pw1 = request.POST.get('pw')

        # FIX: Use filter instead of get()
        data = Customer.objects.filter(unm=unm1, pw=pw1).first()

        if data:
            request.session['name'] = unm1
            request.session['data'] = data.id
            return redirect('/')
        else:
            return render(request, 'login.html', {
                "error": "Invalid Username or Password"
            })

    return render(request, 'login.html')

    
def upload_image(request):
    if request.method == 'POST'and len(request.FILES) !=0:
        image_uploader_obj = ImageUploader()
        image_uploader_obj.photo = request.FILES['image']
        image_uploader_obj.save()

    all_images = ImageUploader.objects.all()

    return render(request=request, template_name="ImageUpload.html", context={'img': all_images})

def delete_data(request, image_id):
    if request.method == 'POST':
        obj = ImageUploader.objects.get(pk=image_id)
        obj.delete()
        # In HttpResponseRedirect take the 'route' of the urls
        return HttpResponseRedirect("/images/")