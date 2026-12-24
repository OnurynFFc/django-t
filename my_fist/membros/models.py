from django.db import models

# Create your models here.
class Membro(models.Model):
    nome = models.CharField(max_length=255)
    sobrenome = models.CharField(max_length=255)
    telefone = models.CharField(max_length=30, blank=True)
    data_entrada = models.DateField(
        "data de entrada",
        blank = True,
        null =True
    )

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"
