from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from users.forms import UserRegistrationForm
from users.models import UserRegistrationModel
from .models import AdminModel

# Create your views here.
def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        print("User ID is = ", usrid)
        try:
            admin = AdminModel.objects.get(username=usrid)
            if check_password(pswd, admin.password):
                request.session['admin_id'] = admin.id
                request.session['admin_username'] = admin.username
                return render(request, 'admins/AdminHome.html')
            else:
                messages.success(request, 'Please Check Your Login Details')
        except AdminModel.DoesNotExist:
            messages.success(request, 'Please Check Your Login Details')
    return render(request, 'AdminLogin.html', {})

def AdminHome(request):
    return render(request, 'admins/AdminHome.html')

def RegisterUsersView(request):
    data = UserRegistrationModel.objects.all()
    return render(request,'admins/viewregisterusers.html',{'data':data})


def ActivaUsers(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        status = 'activated'
        print("PID = ", id, status)
        UserRegistrationModel.objects.filter(id=id).update(status=status)
        data = UserRegistrationModel.objects.all()
        return render(request,'admins/viewregisterusers.html',{'data':data})