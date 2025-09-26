from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator

class Product(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'AV', 'Available'
        SOLD = 'SD', 'Sold'

    class Condition(models.TextChoices):
        NEW = 'NW', 'New'
        LIKE_NEW = 'LN', 'Like New'
        USED = 'UD', 'Used'

    name = models.CharField(max_length=250, db_index=True)
    description = models.TextField(blank=True)
    slug = models.CharField(max_length=250, unique=True)
    buying_price = models.DecimalField(max_digits=5, decimal_places=2, blank=True)
    date_purchased = models.DateField(blank=True, null=True)
    image = models.ImageField(
        upload_to="images",
        default="images/default.png",
        blank=True,
        null=True
    )
    selling_price = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    date_sold = models.DateField(blank=True, null=True)
    stock = models.IntegerField(default=1, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.AVAILABLE)
    condition = models.CharField(max_length=2, choices=Condition.choices, default=Condition.LIKE_NEW)

    created = models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
