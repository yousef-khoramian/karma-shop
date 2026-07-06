from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator
from django.views import View

from account_module.models import User
from user_panel_module.forms import UserPanelForm, UserPanelEditPassForm


# Create your views here.

@method_decorator(login_required,'dispatch')
class UserPanelView(View):
    def get(self, request: HttpRequest):
        user = User.objects.filter(id=request.user.id).first()
        form = UserPanelForm(instance=user)
        context = {
            'form': form,
            'user': user,
        }
        return render(request, 'user_panel_module/user_panel_page.html', context)

    def post(self, request: HttpRequest):
        user = User.objects.filter(id=request.user.id).first()
        form = UserPanelForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
        context = {
            'form': form,
            'user': user,
        }
        return render(request, 'user_panel_module/user_panel_page.html', context)


@method_decorator(login_required,'dispatch')
class UserPanelEditPassView(View):
    def get(self, request: HttpRequest):
        form = UserPanelEditPassForm()
        context = {
            'form': form
        }
        return render(request, 'user_panel_module/user_panel_edit_pass_page.html', context)

    def post(self, request: HttpRequest):
        form = UserPanelEditPassForm(request.POST)
        user = User.objects.filter(id=request.user.id).first()
        if form.is_valid():
            current_password = form.cleaned_data.get('current_password')
            if user.check_password(current_password):
                new_password = form.cleaned_data.get('new_password')
                confirm_new_password = form.cleaned_data.get('confirm_new_password')
                if new_password.isalpha():
                    form.add_error('new_password', 'تمام رمز عبور شما حروف است')
                else:
                    if new_password.isdigit():
                        form.add_error('new_password', 'تمام رمز عبور شما عدد است')
                    else:
                        if new_password != confirm_new_password:
                            form.add_error('confirm_new_password', 'رمز عبور با تکرار رمز عبور مغایرت دارد')
                        else:
                            user.set_password(new_password)
                            user.save()
                            return redirect('account_login')
            else:
                form.add_error('current_password', 'رمز عبور شما اشتباه است')
        context = {
            'form': form
        }
        return render(request, 'user_panel_module/user_panel_edit_pass_page.html', context)
