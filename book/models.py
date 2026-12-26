from django.db import models
from django.contrib.auth.models import User











class ProfileUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    about = models.TextField()





class Category(models.Model):
    name = models.CharField()




class Book(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField()
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)





class Request(models.Model):
    MY_ACTIONS = [
    ('wait', 'wait'),
    ('yes', 'yes'),
    ('no', 'no'),]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    description = models.TextField()
    status = models.CharField(choices=MY_ACTIONS)