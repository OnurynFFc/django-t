from django.db import models

# Create your models here.
class Membro(models.Model):
    nome = models.CharField(max_length=255)
    sobrenome = models.CharField(max_length=255)

