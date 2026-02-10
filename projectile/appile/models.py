from django.db import models

class Books(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
    author_bio = models.TextField(blank=True, null=True)
    review = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

class Movies(models.Model):
    title = models.CharField(max_length=200)
    director = models.CharField(max_length=100)
    release_date = models.DateField()
    # Add this line below:
    poster_url = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.title
