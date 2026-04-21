from django.db import models

class Location(models.Model):
    date      = models.DateTimeField(auto_now_add=True)
    latitude  = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return f"{self.date} | lat={self.latitude}, lon={self.longitude}"
