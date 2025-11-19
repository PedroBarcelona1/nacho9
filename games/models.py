from django.db import models
from django.contrib.auth.models import User

class Game(models.Model):
    room_name = models.CharField(max_length=50, unique=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    board = models.JSONField(default=list)  # Representa el tablero (3x3)
    active_player = models.IntegerField(default=1)  # 1 o 2
    state = models.CharField(max_length=20, default='active')  # 'active' o 'won'

    def __str__(self):
        return self.room_name
