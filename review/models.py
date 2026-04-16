from django.db import models

class Review(models.Model):
    product_name = models.CharField(max_length=100)
    user_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comment = models.TextField()

    def __str__(self):
        return self.product_name

# Create your models here.
