from django.db import models
from django.contrib.auth.models import User

class WinningNumber(models.Model):
    numbers = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class Ticket(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    round = models.IntegerField()

    numbers = models.CharField(max_length=100)

    is_auto = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.numbers