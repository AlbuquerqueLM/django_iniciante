from django.contrib.auth import get_user_model

# Aqui eu preferi criar via script pra fugir das tretas de aspas no PowerShell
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
