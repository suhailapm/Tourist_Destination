from django.db import models

# Create your models here.
from django.db import models

class Destination(models.Model):
    place_name = models.CharField(max_length=200)
    weather = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    google_map_link = models.URLField()
    description = models.TextField()
    image = models.ImageField(upload_to='destination_images')
    def _str_(self):
        return self.place_name


