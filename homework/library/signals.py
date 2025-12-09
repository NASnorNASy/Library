from django.db.models.signals import post_save, post_delete
from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from .models import Book
import logging

logger = logging.getLogger('signals')


@receiver(post_delete, sender=Book)
def book_deleted(sender, instance, **kwargs):
    msg = f'Deleted book: {instance.title}'
    logger.info(msg)
    print(f"[SIGNAL] {msg}")


@receiver(post_save, sender=Book)
def book_saved(sender, instance, created, **kwargs):
    if created:
        msg = f'Created book: {instance.title}'
    else:
        msg = f'Updated book: {instance.title}'

    logger.info(msg)
    print(f"[SIGNAL] {msg}")


@receiver(user_logged_in)
def login_user(sender, request, user, **kwargs):
    msg = f'User logged in: {user.username}'
    logger.info(msg)
    print(f"[SIGNAL] {msg}")

@receiver(user_logged_out)
def logout_user(sender, request, user, **kwargs):
    msg = f'User logged out: {user.username}'
    logger.info(msg)
    print(f"[SIGNAL] {msg}")