from django.contrib import admin
from .models import User, Tombola, Ticket

admin.site.register(User)
admin.site.register(Tombola)
admin.site.register(Ticket)

# Register your models here.
