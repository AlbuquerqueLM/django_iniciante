import os
import django

# Aqui eu preferi fazer o bootstrap do Django manualmente pra driblar as aspas do PowerShell
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django.contrib.auth import get_user_model  # noqa: E402

User = get_user_model()
username = "admin"
email = "9399crimson@tiffincrane.com"
password = "admin"

u, created = User.objects.get_or_create(username=username, defaults={"email": email})
u.email = email
u.is_superuser = True
u.is_staff = True
u.set_password(password)
u.save()
print("created" if created else "updated")
