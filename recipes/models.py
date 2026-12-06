from django.db import models


class Player(models.Model):
    name = models.CharField(max_length=150, unique=True)
    high_score = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    def update_high_score(self, score):
        if score > self.high_score:
            self.high_score = score
            self.save(update_fields=["high_score"])
