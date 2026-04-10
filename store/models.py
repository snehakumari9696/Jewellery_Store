from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image=models.URLField(null=True, blank=True)

    def __str__(self):
        return self.name