from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Student(models.Model):
    name = models.CharField(max_length=100, blank=False)
    roll_no = models.IntegerField()
    email = models.EmailField(unique=True)
    marks = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)

    def __str__(self):
        return self.name
