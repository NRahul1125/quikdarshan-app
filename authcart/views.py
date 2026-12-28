from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages

from django.contrib.auth import authenticate,login,logout
# Create your views here.
def signup(request):
    if request.method=="POST":
        email=request.POST['email']
        password=request.POST['pass1']
        confirm_password=request.POST['pass2']
        if password!=confirm_password:
            messages.warning(request,"Password is Not Matching")
            return render(request,"authentication/signup.html")
        if User.objects.filter(username=email).exists():
            messages.info(request,"Email is Taken")
            return render(request,"authentication/signup.html")
        user = User.objects.create_user(email,email,password)
        user.save()
        login(request, user)
        messages.success(request,"Account created. You are now logged in.")
        return redirect('/')
    return render(request,"authentication/signup.html")

def handlelogin(request):
    # Where to send the user after login ('next' must be a local path).
    next_url = request.POST.get('next') or request.GET.get('next') or '/'
    if not next_url.startswith('/'):
        next_url = '/'

    if request.method=="POST":

        username=request.POST['email']
        userpassword=request.POST['pass1']
        myuser=authenticate(username=username,password=userpassword)

        if myuser is not None:
            login(request,myuser)
            messages.success(request,"Login Success")
            return redirect(next_url)

        else:
            messages.error(request,"Invalid Credentials")
            return redirect('/auth/login')
    return render(request,"authentication/login.html", {'next': next_url})

def handlelogout(request):
    logout(request)
    messages.info(request,"Logout Success")
    return redirect('/auth/login')