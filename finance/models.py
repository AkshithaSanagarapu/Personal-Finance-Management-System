from django.db import models
from django.conf import settings

class Transaction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    category = models.CharField(max_length=60)
    kind = models.CharField(max_length=7, choices=[('income', 'Income'), ('expense', 'Expense')])
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()

class Budget(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    category = models.CharField(max_length=60)
    month = models.DateField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user', 'category', 'month'], name='unique_budget')]

class Preference(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    currency = models.CharField(max_length=3, default='INR')
    daily_limit = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    sources = models.JSONField(default=list)
