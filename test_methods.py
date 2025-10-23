import os
import django

# Aqui eu criei um teste rápido pra validar total_votes() e has_votes()
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from polls.models import Question  # noqa: E402

q = Question.objects.first()
if q:
    print(q.question_text)
    print("Total votes:", q.total_votes())
    print("Has votes?", q.has_votes())
else:
    print("Nenhuma Question encontrada.")
