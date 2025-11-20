from django import forms
from .models import User, Ticket, Tombola


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'identifier', 'email']



class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['price']



class TombolaForm(forms.ModelForm):
    class Meta:
        model = Tombola
        fields = ['name', 'description', 'is_active', 'winners_count']