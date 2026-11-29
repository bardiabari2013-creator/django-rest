from django.core.validators import MinValueValidator
from django.db import models
class Catergory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    category = models.ForeignKey(Catergory, on_delete=models.PROTECT, related_name='items')
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    image = models.ImageField(upload_to='menu/', blank=True)
    is_avalible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name','id']
        

    def __str__(self):
            return self.name