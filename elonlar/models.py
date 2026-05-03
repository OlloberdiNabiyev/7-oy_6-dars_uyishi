from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    full_name = models.CharField(max_length=150)
    address = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name

class Category(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f'nomi: {self.name}, id: {self.name}'

class Elon(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to='images/elonlar/')
    author = models.ManyToManyField(Author, related_name='elons')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    
    
    def __str__(self):
        return self.title
    
    def __repr__(self):
        return f'id: {self.pk},nomi: {self.title}'
    
class Comment(models.Model):
    text = models.TextField()

    elon = models.ForeignKey(Elon,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return f'by: {self.user}, text: {self.text}'
    
class ElonMark(models.Model):
    elon = models.ForeignKey(Elon,on_delete=models.CASCADE,related_name='elonmarks')
    user = models.ForeignKey(User,on_delete=models.CASCADE)

