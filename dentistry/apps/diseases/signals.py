from django.dispatch import receiver
from django.db.models.signals import post_delete, post_save, post_init
from .models import Disease, SubcategoryOfDisease
from django.conf import settings
import os
from django.core.cache import cache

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
        

@receiver(post_save, sender=Disease)
def warning_message_for_save_disease(sender, created, **kwargs):
    title = str(kwargs['instance'].title)
    cache.set('title_disease', title)
        
    
