from django.db import models


class Counter(models.Model):
    title = models.CharField(max_length=200, default="Tasbih")
    count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.title}: {self.count}"