from django.db import models
from django.contrib.auth.models import User


class Log(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='collection')
    fare = models.DecimalField(max_digits=5, decimal_places=2)
    promotions = models.DecimalField(max_digits=5, decimal_places=2)
    tips = models.DecimalField(max_digits=5, decimal_places=2)
    mileage = models.DecimalField(max_digits=5, decimal_places=2)
    gas_price = models.DecimalField(max_digits=5, decimal_places=2)
    mpg = models.DecimalField(max_digits=5, decimal_places=2)
    hours = models.DecimalField(max_digits=5, decimal_places=2)
    rides = models.IntegerField(default=0)

    