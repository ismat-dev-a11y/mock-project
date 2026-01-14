from django.db import models
from django.db.models import Q, CheckConstraint, Index


class ProductStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    INACTIVE = "inactive", "Inactive"
    ARCHIVED = "archived", "Archived"


class ProductQuerySet(models.QuerySet):
    def active(self):
        return self.filter(status=ProductStatus.ACTIVE)


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=ProductStatus.choices,
        default=ProductStatus.ACTIVE
    )
    extra_data = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ProductQuerySet.as_manager()

    class Meta:
        indexes = [
            Index(fields=["name"]),
            Index(fields=["status"]),
            Index(
                fields=["-created_at"],
                condition=Q(status="active"),
            ),
        ]
        constraints = [
            CheckConstraint(
                check=Q(price__gte=0),
                name="price_not_negative",
            ),
        ]

    def __str__(self):
        return self.name
