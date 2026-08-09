from django import forms
from django.contrib.auth.models import User
from .models import Message


class RegisterForm(forms.ModelForm):
    """用户注册表单"""
    password = forms.CharField(widget=forms.PasswordInput, label='密码')
    password2 = forms.CharField(widget=forms.PasswordInput, label='确认密码')

    class Meta:
        model = User
        fields = ['username', 'email']
        labels = {'username': '用户名', 'email': '邮箱（选填）'}

    def clean_password2(self):
        cd = self.cleaned_data
        if cd.get('password') != cd.get('password2'):
            raise forms.ValidationError('两次输入的密码不一致')
        return cd.get('password2')


class MessageForm(forms.ModelForm):
    """留言发布表单"""
    class Meta:
        model = Message
        fields = ['title', 'content', 'image']
        labels = {'title': '标题', 'content': '内容', 'image': '图片（选填）'}
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5, 'placeholder': '说说今天让你开心的事……'}),
        }
