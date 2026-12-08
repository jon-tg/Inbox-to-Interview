from django.db import models

class Application(models.Model):
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    date_applied = models.DateField()
    status = models.CharField(max_length=30, default="applied")

    def __str__(self):
        return f"{self.role} at {self.company}"