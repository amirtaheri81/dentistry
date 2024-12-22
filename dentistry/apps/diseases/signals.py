from django.dispatch import receiver
from django.db.models.signals import post_delete
from .models import Disease, SubcategoryOfDisease
from django.conf import settings
import os

@receiver(post_delete, sender=Disease)
def delete_disease_image(sender, **kwargs):
    path = settings.MEDIA_ROOT+str(kwargs['instance'].image)
    if os.path.isfile(path):
        os.remove(path)


@receiver(post_delete, sender=SubcategoryOfDisease)
def delete_disease_image(sender, **kwargs):
    path = settings.MEDIA_ROOT+str(kwargs['instance'].image)
    if os.path.isfile(path):
        os.remove(path)