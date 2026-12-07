from django.db import models


class Recado(models.Model):
    autor = models.CharField(max_length=40, default="Anónimo")
    texto = models.CharField(max_length=140)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]

    def __str__(self):
        return f"{self.autor}: {self.texto[:30]}"