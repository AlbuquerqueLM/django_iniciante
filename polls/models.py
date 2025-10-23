from django.db import models
from django.db.models import Sum


class Question(models.Model):
    # Aqui, conforme pedido, eu puxei os campos básicos do tutorial
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        # Nessa linha de baixo, optei por retornar o texto para facilitar a visualização no admin
        return self.question_text

    def total_votes(self):
        """
        Retorna o total de votos de todas as Choice relacionadas a essa Question.
        """
        # Aqui eu uso aggregate com Sum pelos votos para ganhar simplicidade e performance
        aggregate = self.choice_set.aggregate(total=Sum('votes'))
        total = aggregate['total'] or 0
        return total

    def has_votes(self):
        """
        Retorna True se houver votos; caso contrário, False.
        """
        # Mantive a checagem simples, porque a clareza ajuda no teste depois
        return self.total_votes() > 0


class Choice(models.Model):
    # Aqui conecto a alternativa à pergunta com ForeignKey, seguindo o tutorial à risca
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        # Mostrar o texto da alternativa ajuda no admin e no shell
        return self.choice_text
