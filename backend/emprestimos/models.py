from django.db import models

class Emprestimo(models.Model):
    class Status(models.TextChoices):
        EMPRESTADO = 'EMPRESTADO', 'Emprestado'
        DEVOLVIDO = 'DEVOLVIDO', 'Devolvido'

    data_emprestimo = models.DateField()
    data_devolucao = models.DateField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.EMPRESTADO)
    leitor = models.ForeignKey('leitores.Leitor', on_delete=models.CASCADE)
    livro = models.ForeignKey('livros.Livro', on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.leitor} - {self.livro}'
