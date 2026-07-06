
from django import forms
from django.forms import TextInput, FileInput, PasswordInput

from account_module.models import User


class UserPanelForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','first_name','last_name','avatar']
        widgets={
            'username':TextInput(attrs={
                'class':'form-control text-right'
            }),
            'first_name': TextInput(attrs={
                'class': 'form-control text-right'
            }),
            'last_name': TextInput(attrs={
                'class': 'form-control text-right'
            }),
            'avatar': FileInput(attrs={
                'class': 'form-control text-right'
            }),
        }


class UserPanelEditPassForm(forms.Form):
    current_password=forms.CharField(label='رمز فعلی',widget=PasswordInput(attrs={
        'class':'form-control text-right'
    }))
    new_password = forms.CharField(min_length=8,max_length=12,label='رمز جدید',widget=PasswordInput(attrs={
        'class': 'form-control text-right'
    }))
    confirm_new_password = forms.CharField(label='تکرار رمز جدید',widget=PasswordInput(attrs={
        'class': 'form-control text-right'
    }))