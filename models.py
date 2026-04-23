from django.db import models

class Album(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Musica(models.Model):
    titulo = models.CharField(max_length=100)
    artista = models.CharField(max_length=100)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo