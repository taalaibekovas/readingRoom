import random
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from user.forms import RegisterForm, LoginForm, VeryfyForm  
from django.contrib.auth import authenticate, login, logout
from user.models import Profile, SMSCodes
from django.core.mail import send_mail

def send_email(email, code, username=''):
    subject = "Код подтверждения регистрации"

    message = (
        f'Здравствуйте, {username}!\n\n'
        f'Ваш код подтверждения: {code}\n\n'
        'Введите этот код на странице подтверждения регистрации.'
    )
    return send_mail(
        subject=subject, 
        message=message, 
        from_email=None,
        recipient_list=[email],
        fail_silently=False,
    )

def register_form_view(request):
    if request.method == 'GET':
        return render(request, 'users/register.html', {'form': RegisterForm()})
    elif request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            username = form.cleaned_data['username']
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            avatar = form.cleaned_data['avatar']
            bio = form.cleaned_data['bio']

            user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password,
                is_active=False
            )
            Profile.objects.create(
                user=user,
                avatar=avatar, 
                bio=bio
            )
            code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
            SMSCodes.objects.create(
                user=user,
                code=code
            )
            send_email(
                email=email,
                code=code,
                username=username,
            )
            return redirect('veryfy')
        else:
            return render(request, 'user/register.html', {'form': form})

def veryfy_view(request):
    if request.method == 'GET':
        return render(request, 'users/veryfy.html', {'form': VeryfyForm()})
    elif request.method == 'POST':
        form = VeryfyForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']
            if SMSCodes.objects.filter(code=code).exists():
                sms_code = SMSCodes.objects.get(code=code)
                sms_code.user.is_active = True
                sms_code.user.save()
                sms_code.delete()
                return redirect('login')
            else:
                form.add_error(None, 'Invalid code')
                return render(request, 'users/veryfy.html', {'form':form})
            
def login_view(request):
    if request.method == 'GET':
        return render(request, 'users/login.html', {'form': LoginForm()})
    elif request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(**form.cleaned_data)

            if user:
                login(request, user)
                return redirect('post_list')
            else:
                form.add_error(None, 'Invalid credentials')
                return render(request, 'users/login.html', {'form': form}) 

def logout_view(request):
    logout(request)
    return redirect('post_list')

def profile_view(request):
    if request.method == 'GET':
        return render(request, 'users/profile.html')

