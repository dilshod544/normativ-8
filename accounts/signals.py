from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


@receiver(post_save, sender=User)
def log_user_registered(sender, instance, created, **kwargs):
    if created:
        print(f"Yangi foydalanuvchi ro'yxatdan o'tdi: {instance.username}")
