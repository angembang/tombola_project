import uuid
from django.utils import timezone
from django.db import models
from django.db.models.fields import UUIDField


# Create your models here.
class User(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    identifier = models.CharField(max_length=50, unique=True)
    email = models.CharField(max_length=100, unique=True)


    def __str__(self):
        return f" {self.first_name} {self.last_name} ({self.identifier})"


class Tombola(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=500)
    is_active = models.BooleanField(default=True)
    winners_count = models.IntegerField(default=1)

    def __str__(self):
        return self.name


class Ticket(models.Model):
    number = UUIDField(default=uuid.uuid1, unique=True, editable=False)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateField(default=timezone.now())
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tickets')
    tombola = models.ForeignKey(Tombola, on_delete=models.CASCADE, related_name='tickets')

    def __str__(self):
        return f" {self.number} {self.owner}"


