import os
import django
from django.utils import timezone

# Aqui eu escolhi um script simples pra popular as perguntas e alternativas
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from polls.models import Question, Choice  # noqa: E402

# Pergunta 1
q1, _ = Question.objects.get_or_create(
    question_text="Qual sua linguagem com maior afinidade?",
    defaults={"pub_date": timezone.now()},
)
Choice.objects.get_or_create(question=q1, choice_text="Python", defaults={"votes": 0})
Choice.objects.get_or_create(question=q1, choice_text="JavaScript", defaults={"votes": 0})
Choice.objects.get_or_create(question=q1, choice_text="Java", defaults={"votes": 0})
Choice.objects.get_or_create(question=q1, choice_text="C#", defaults={"votes": 0})

# Pergunta 2
q2, _ = Question.objects.get_or_create(
    question_text="Com qual linguagem você sente mais dificuldade?",
    defaults={"pub_date": timezone.now()},
)
Choice.objects.get_or_create(question=q2, choice_text="C++", defaults={"votes": 0})
Choice.objects.get_or_create(question=q2, choice_text="JavaScript", defaults={"votes": 0})
Choice.objects.get_or_create(question=q2, choice_text="Go", defaults={"votes": 0})
Choice.objects.get_or_create(question=q2, choice_text="Rust", defaults={"votes": 0})

# Pergunta 3
q3, _ = Question.objects.get_or_create(
    question_text="Quais frameworks você já trabalhou?",
    defaults={"pub_date": timezone.now()},
)
Choice.objects.get_or_create(question=q3, choice_text="Django", defaults={"votes": 0})
Choice.objects.get_or_create(question=q3, choice_text="React", defaults={"votes": 0})
Choice.objects.get_or_create(question=q3, choice_text="Flask", defaults={"votes": 0})
Choice.objects.get_or_create(question=q3, choice_text="Angular", defaults={"votes": 0})

# Pergunta 4
q4, _ = Question.objects.get_or_create(
    question_text="Qual seu nível de versionamento em Git?",
    defaults={"pub_date": timezone.now()},
)
Choice.objects.get_or_create(question=q4, choice_text="Iniciante", defaults={"votes": 0})
Choice.objects.get_or_create(question=q4, choice_text="Intermediário", defaults={"votes": 0})
Choice.objects.get_or_create(question=q4, choice_text="Avançado", defaults={"votes": 0})
Choice.objects.get_or_create(question=q4, choice_text="Especialista", defaults={"votes": 0})

print("Seed concluído com sucesso.")
