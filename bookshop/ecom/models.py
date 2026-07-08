from django.db import models

# Create your models here.
class Genre(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title
    

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    nop = models.IntegerField(default=0)
    isbn = models.CharField(max_length=200)
    publish_year = models.IntegerField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    cover_image = models.ImageField(upload_to="book/")
    price = models.IntegerField(null=True, blank=True)
    description = models.TextField(null=True, blank=True, default="N/A")

    def __str__(self):
        return self.title