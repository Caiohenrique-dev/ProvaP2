from django import forms
from django.contrib import admin
from django.contrib.auth.hashers import make_password
from .models import Leitor

class LeitorAdminForm(forms.ModelForm):
    senha = forms.CharField(max_length=128, required=False, widget=forms.PasswordInput,
                            help_text='Deixe em branco para manter a senha atual ao editar.')

    class Meta:
        model = Leitor
        fields = ('nome', 'email', 'senha')

    def clean_senha(self):
        senha = self.cleaned_data.get('senha')
        if senha:
            return make_password(senha)
        if self.instance.pk:
            return self.instance.senha
        raise forms.ValidationError('Informe uma senha.')

@admin.register(Leitor)
class LeitorAdmin(admin.ModelAdmin):
    form = LeitorAdminForm
    list_display = ('nome', 'email', 'data_cadastro')
    search_fields = ('nome', 'email')
