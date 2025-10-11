from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.utils.text import slugify
from django.urls import reverse
import itertools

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
    slug = models.CharField(max_length=250, unique=True, blank=True)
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
    creator=models.ForeignKey(User, on_delete=models.CASCADE, related_name="products", default=User, null=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("product-detail", args=[self.slug])

    # Overrides save method of product model, fix issue of getting blank slug when saving new product
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            for i in itertools.count(1):
                if not Product.objects.filter(slug=slug).exists():
                    break
                slug = f"{base_slug}-{i}"
            self.slug = slug
        super().save(*args, **kwargs)



