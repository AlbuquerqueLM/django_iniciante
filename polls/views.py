from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseNotFound
from django.shortcuts import get_object_or_404

from .models import Choice, Question


def index(request):
    # Aqui, conforme pedido, deixei uma listagem simples sem template para focar no objetivo
    latest = Question.objects.order_by("-pub_date")[:5]
    lines = ["Ultimas perguntas:"]
    for q in latest:
        lines.append(f"- ({q.id}) {q.question_text} - total_votes={q.total_votes()} has_votes={q.has_votes()}")
    # Optei por simplificar o output em texto puro para complementar o trabalho sem criar templates agora
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def detail(request, question_id: int):
    # Nessa linha, uso get_object_or_404 pra uma resposta mais direta e amigável
    q = get_object_or_404(Question, pk=question_id)
    lines = [f"Pergunta: {q.question_text}", "Alternativas:"]
    for c in q.choice_set.all():
        lines.append(f"- ({c.id}) {c.choice_text} [votos={c.votes}]")
    # Optei por mostrar os IDs para facilitar o POST manual em /vote/
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def results(request, question_id: int):
    q = get_object_or_404(Question, pk=question_id)
    lines = [f"Resultados: {q.question_text}"]
    for c in q.choice_set.all().order_by("-votes"):
        lines.append(f"- {c.choice_text}: {c.votes} votos")
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def vote(request, question_id: int):
    # Aqui deixei o endpoint funcional via POST: choice=<choice_id>
    if request.method != "POST":
        return HttpResponseBadRequest("Use POST com 'choice=<choice_id>'")

    q = get_object_or_404(Question, pk=question_id)
    try:
        choice_id = int(request.POST.get("choice", ""))
    except ValueError:
        return HttpResponseBadRequest("Param 'choice' invalido")

    try:
        choice = q.choice_set.get(pk=choice_id)
    except Choice.DoesNotExist:
        return HttpResponseNotFound("Choice nao encontrada para esta pergunta")

    # Nessa linha de baixo, incrementei o voto de forma direta para manter o exemplo enxuto
    choice.votes += 1
    choice.save()
    # Optei por redirecionar mentalmente para results, mas para simplificar devolvo uma mensagem direta
    return HttpResponse(
        f"Voto computado em '{choice.choice_text}'. Total agora: {choice.votes}. \n"
        f"Veja resultados em /polls/{q.id}/results/",
        content_type="text/plain; charset=utf-8",
    )
