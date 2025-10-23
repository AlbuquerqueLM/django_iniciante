from django.contrib import admin
from .models import Question, Choice


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    # Aqui, conforme pedido, puxei os campos pra listar no admin de forma prática
    list_display = ("question_text", "pub_date", "total_votes", "has_votes")
    search_fields = ("question_text",)
    list_filter = ("pub_date",)


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    # Nessa linha, deixei visível o texto e os votos pra facilitar o acompanhamento das respostas
    list_display = ("choice_text", "question", "votes")
    search_fields = ("choice_text",)
