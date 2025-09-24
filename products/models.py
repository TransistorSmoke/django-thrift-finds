from django.db import models
from django.core.validators import MinValueValidator

class Product(models.Model):
    name = models.CharField(max_length=250, db_index=True)
    decription = models.TextField(blank=True)
    slug = models.CharField(max_length=250, unique=True)
    price = models.DecimalField(max_digits=4, decimal_places=2)
    image = models.ImageField(
        upload_to="images",
        default="images/default.png",
        blank=True,
        null=True
    )
    stock = models.IntegerField(default=1, validators=[MinValueValidator(0)])

    def __str__(self):
        return self.name
