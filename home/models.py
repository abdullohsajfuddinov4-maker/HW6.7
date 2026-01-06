from django.db import models

# Create your models here.
class Phone(models.Model):
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    GB = models.IntegerField()
    price = models.IntegerField()
    color = models.CharField(max_length=50)
    country = models.CharField(max_length=100)
    create_at = models.DateField(auto_now_add=True)


    def __str__(self):
        return f'{self.make}-{self.model}'
