from django.db.models.signals import pre_save
from django.dispatch import receiver
from book.models import *
from django.contrib.auth.models import User




@receiver(pre_save, sender=Category)
def upper_word_of_book_title(sender, instance, **kwargs):
    instance.name = instance.name.upper()
    print(instance.name)


    
